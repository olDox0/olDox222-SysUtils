# doxcom_sys/transfer/orn_client.py
"""Cliente ORN: handshake SHA + requisição de inferência via doxcom.

Resolução do alvo (C1), em ordem: IP fixo (host_ip) > IP literal > próprio nó
(loopback) > discovery por beacon. O handshake resolve sozinho; nunca confia em
`_server_ip` vazio.
"""
import asyncio
import ipaddress
import time
import uuid
from typing import Optional

from doxcom_sys.config import DEFAULT_DATA_PORT
from doxcom_sys.core.identity import NodeIdentity
from doxcom_sys.core.sha_handshake import compute_repo_sha
from doxcom_sys.discovery.beacon import DiscoveryBeacon
from doxcom_sys.transport.framing import FramingProtocol, MsgType


class OrnClientError(Exception):
    """Erro específico do cliente ORN."""
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")


_RESP_MARGIN_S = 5.0


def _is_ip(value: str) -> bool:
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


class OrnClient:
    """Cliente ORN com handshake SHA e inferência via doxcom."""

    def __init__(self, target_codename: str, timeout: float = 120.0,
                 host_ip: Optional[str] = None, port: Optional[int] = None,
                 discovery_timeout: float = 5.0, connect_timeout: float = 10.0):
        self.target = target_codename
        self.timeout = timeout
        self.discovery_timeout = discovery_timeout
        self.connect_timeout = connect_timeout
        self.identity = NodeIdentity.load_or_create()
        self._pinned_ip = host_ip
        self._pinned_port = port
        self._connected = False
        self._server_ip: Optional[str] = None
        self._server_port: int = port or DEFAULT_DATA_PORT

    async def _resolve_target(self) -> tuple[str, int]:
        """Resolve IP/porta do alvo e grava em _server_ip/_server_port."""
        if self._pinned_ip:
            return self._set_target(self._pinned_ip, self._pinned_port or DEFAULT_DATA_PORT)

        if _is_ip(self.target):
            return self._set_target(self.target, self._pinned_port or DEFAULT_DATA_PORT)

        if self.target.lower() in [self.identity.codename, self.identity.node_id.lower()]:
            return self._set_target("127.0.0.1", DEFAULT_DATA_PORT)

        beacon = DiscoveryBeacon()
        await beacon.start()
        try:
            start = asyncio.get_event_loop().time()
            while (asyncio.get_event_loop().time() - start) < self.discovery_timeout:
                await asyncio.sleep(0.1)
                peer = beacon.peers.find_peer(self.target)
                if peer:
                    return self._set_target(peer.ip, peer.tcp_port)
        finally:
            await beacon.stop()

        raise OrnClientError(
            "DISCOVERY_FAILED",
            f"Nó '{self.target}' não encontrado em {self.discovery_timeout:g}s "
            f"(dica: use --host-ip se o broadcast não atravessa a rede)")

    def _set_target(self, ip: str, port: int) -> tuple[str, int]:
        self._server_ip, self._server_port = ip, port
        return ip, port

    async def _connect(self):
        """open_connection com erros nomeados: PEER_GONE (recusado/inalcançável) | TIMEOUT (firewall?)."""
        where = f"{self._server_ip}:{self._server_port}"
        try:
            return await asyncio.wait_for(
                asyncio.open_connection(self._server_ip, self._server_port),
                timeout=self.connect_timeout)
        except asyncio.TimeoutError:
            raise OrnClientError(
                "TIMEOUT", f"sem conexão com {where} em {self.connect_timeout:g}s "
                           f"(firewall bloqueando a porta? rode: sysutils doxnet doctor)")
        except OSError as e:
            raise OrnClientError(
                "PEER_GONE", f"{where} não aceitou conexão ({type(e).__name__}); "
                             f"o nó está rodando? (sysutils doxnet run)")

    def _local_sha(self) -> str:
        from doxcom_sys.utils import paths as _paths
        try:
            return compute_repo_sha(_paths.repo_root())
        except Exception as e:
            raise OrnClientError("SHA_UNAVAILABLE", f"não foi possível ler o commit local: {e}")

    async def handshake(self) -> dict:
        """Handshake SHA (commit git do repo doxcom) com o host ORN."""
        local_sha = self._local_sha()
        if self._server_ip is None:
            await self._resolve_target()

        reader, writer = await self._connect()
        try:
            # O campo do protocolo chama-se "sha256" por compatibilidade; o valor é o commit id.
            hello_meta = {
                "sha256": local_sha,
                "node_id": self.identity.node_id,
                "codename": self.identity.codename,
                "ts": time.time(),
                "model_wanted": "qwen2.5-coder-q2k"
            }
            writer.write(FramingProtocol.encode_frame(MsgType.ORN_HELLO, hello_meta))
            await writer.drain()

            msg_type, meta, _ = await asyncio.wait_for(
                FramingProtocol.decode_frame(reader), timeout=10.0)

            if msg_type != MsgType.ORN_HELLO_ACK:
                raise OrnClientError("PROTOCOL", f"Esperava ACK, recebeu {msg_type}")

            if meta.get("error") == "SHA_UNAVAILABLE":
                raise OrnClientError("SHA_UNAVAILABLE", "o host não conseguiu ler o próprio commit (.git ausente)")

            if not meta.get("sha_ok"):
                raise OrnClientError(
                    "SHA_DRIFT",
                    f"SHA divergente: local={local_sha[:16]}... remoto={meta.get('remote_sha', '?')[:16]}... "
                    f"(faça git pull nos dois nós)")

            self._connected = True
            return meta

        finally:
            writer.close()
            await writer.wait_closed()

    async def infer(self, prompt: str, max_tokens: int = 256) -> dict:
        """Envia requisição de inferência e aguarda resposta."""
        if not self._connected:
            await self.handshake()

        reader, writer = await self._connect()
        try:
            req_id = str(uuid.uuid4())[:8]
            req_meta = {
                "req_id": req_id,
                "prompt": prompt,
                "max_tokens": max_tokens,
                "timeout_s": self.timeout
            }
            writer.write(FramingProtocol.encode_frame(MsgType.ORN_INFER_REQ, req_meta))
            await writer.drain()

            # Margem: o erro TIMEOUT nomeado do servidor (timeout_s) deve chegar ANTES do nosso.
            try:
                msg_type, meta, _ = await asyncio.wait_for(
                    FramingProtocol.decode_frame(reader), timeout=self.timeout + _RESP_MARGIN_S)
            except asyncio.TimeoutError:
                raise OrnClientError("TIMEOUT", f"sem resposta do host em {self.timeout + _RESP_MARGIN_S:g}s")

            if msg_type == MsgType.ORN_INFER_RESP:
                return {
                    "success": True,
                    "req_id": req_id,
                    "text": meta.get("text", ""),
                    "elapsed_s": meta.get("elapsed_s", 0.0),
                    "tokens": meta.get("tokens", 0)
                }
            if msg_type == MsgType.ORN_INFER_ERR:
                raise OrnClientError(meta.get("code", "UNKNOWN"), meta.get("msg", "Erro desconhecido"))
            raise OrnClientError("PROTOCOL", f"Resposta inesperada: {msg_type}")

        finally:
            writer.close()
            await writer.wait_closed()

    async def close(self):
        """Fecha conexão (no-op no momento, mas reserva para futuro)."""
        self._connected = False


# ── Self-test ────────────────────────────────────────────────────────────────
async def self_test_loopback():
    """Valida instanciação e resolução do alvo sem rede."""
    print("[TESTE] Validando OrnClient...")
    client = OrnClient("127.0.0.1")
    assert client.identity.codename is not None
    ip, port = await client._resolve_target()
    assert (ip, port) == ("127.0.0.1", DEFAULT_DATA_PORT)
    print("[OK] OrnClient resolve IP literal")
    return True


if __name__ == "__main__":
    asyncio.run(self_test_loopback())
