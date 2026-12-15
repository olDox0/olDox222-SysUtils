# doxcom_sys/transfer/orn_client.py
"""Cliente ORN: handshake SHA + requisição de inferência via doxcom."""
import asyncio
import json
import time
import uuid
from pathlib import Path
from typing import Optional, Callable

from doxcom_sys.config import DEFAULT_DATA_PORT
from doxcom_sys.core.identity import NodeIdentity
from doxcom_sys.core.sha_handshake import compute_repo_sha, verify_sha_match
from doxcom_sys.discovery.beacon import DiscoveryBeacon
from doxcom_sys.transport.client import NodeClient
from doxcom_sys.transport.framing import FramingProtocol, MsgType


class OrnClientError(Exception):
    """Erro específico do cliente ORN."""
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")


class OrnClient:
    """Cliente ORN com handshake SHA e inferência via doxcom."""
    
    def __init__(self, target_codename: str, timeout: float = 120.0):
        self.target = target_codename
        self.timeout = timeout
        self.identity = NodeIdentity.load_or_create()
        self._connected = False
        self._server_ip: Optional[str] = None
        self._server_port: int = DEFAULT_DATA_PORT
    
    async def _resolve_target(self) -> tuple[str, int]:
        """Resolve IP e porta do target via discovery."""
        from doxcom_sys.utils.net_tools import get_local_ip
        
        # Loopback: se o target é o próprio codinome
        if self.target.lower() in [self.identity.codename, self.identity.node_id.lower()]:
            return "127.0.0.1", DEFAULT_DATA_PORT
        
        # Discovery via beacon
        beacon = DiscoveryBeacon()
        await beacon.start()
        try:
            start = asyncio.get_event_loop().time()
            while (asyncio.get_event_loop().time() - start) < 5.0:
                await asyncio.sleep(0.3)
                peer = beacon.peers.find_peer(self.target)
                if peer:
                    self._server_ip = peer.ip
                    self._server_port = peer.tcp_port
                    return peer.ip, peer.tcp_port
        finally:
            await beacon.stop()
        
        raise OrnClientError("DISCOVERY_FAILED", f"Nó '{self.target}' não encontrado em 5s")
    
    async def handshake(self) -> dict:
        """Handshake SHA com o host ORN."""
        reader, writer = await asyncio.open_connection(self._server_ip, self._server_port)
        try:
            # Calcula SHA local
            from doxcom_sys.utils import paths as _paths
            repo_root = _paths.repo_root()
            local_sha = compute_repo_sha(repo_root)
            
            # Envia ORN_HELLO
            hello_meta = {
                "sha256": local_sha,
                "node_id": self.identity.node_id,
                "codename": self.identity.codename,
                "ts": time.time(),
                "model_wanted": "qwen2.5-coder-q2k"
            }
            frame = FramingProtocol.encode_frame(MsgType.ORN_HELLO, hello_meta)
            writer.write(frame)
            await writer.drain()
            
            # Aguarda ORN_HELLO_ACK
            msg_type, meta, _ = await asyncio.wait_for(
                FramingProtocol.decode_frame(reader),
                timeout=10.0
            )
            
            if msg_type != MsgType.ORN_HELLO_ACK:
                raise OrnClientError("PROTOCOL", f"Esperava ACK, recebeu {msg_type}")
            
            if not meta.get("sha_ok"):
                raise OrnClientError("SHA_DRIFT", 
                    f"SHA divergente: local={local_sha[:16]}... remoto={meta.get('remote_sha', '?')[:16]}...")
            
            self._connected = True
            return meta
            
        finally:
            writer.close()
            await writer.wait_closed()
    
    async def infer(self, prompt: str, max_tokens: int = 256) -> dict:
        """Envia requisição de inferência e aguarda resposta."""
        if not self._connected:
            await self.handshake()
        
        reader, writer = await asyncio.open_connection(self._server_ip, self._server_port)
        try:
            req_id = str(uuid.uuid4())[:8]
            req_meta = {
                "req_id": req_id,
                "prompt": prompt,
                "max_tokens": max_tokens,
                "timeout_s": self.timeout
            }
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_REQ, req_meta)
            writer.write(frame)
            await writer.drain()
            
            # Aguarda resposta (ORN_INFER_RESP ou ORN_INFER_ERR)
            msg_type, meta, _ = await asyncio.wait_for(
                FramingProtocol.decode_frame(reader),
                timeout=self.timeout
            )
            
            if msg_type == MsgType.ORN_INFER_RESP:
                return {
                    "success": True,
                    "req_id": req_id,
                    "text": meta.get("text", ""),
                    "elapsed_s": meta.get("elapsed_s", 0.0),
                    "tokens": meta.get("tokens", 0)
                }
            elif msg_type == MsgType.ORN_INFER_ERR:
                raise OrnClientError(
                    meta.get("code", "UNKNOWN"),
                    meta.get("msg", "Erro desconhecido")
                )
            else:
                raise OrnClientError("PROTOCOL", f"Resposta inesperada: {msg_type}")
                
        finally:
            writer.close()
            await writer.wait_closed()
    
    async def close(self):
        """Fecha conexão (no-op no momento, mas reserva para futuro)."""
        self._connected = False


# ── Self-test loopback ───────────────────────────────────────────────────────
async def self_test_loopback():
    """Teste loopback: cliente e servidor na mesma máquina."""
    print("[TESTE] Validando OrnClient loopback...")
    
    # Simula handshake (sem servidor real, só valida a estrutura)
    client = OrnClient("bluebaby")
    client._server_ip = "127.0.0.1"
    client._server_port = DEFAULT_DATA_PORT
    client._connected = True
    
    # Valida que o cliente pode ser instanciado
    assert client.identity.codename is not None
    assert client.target == "bluebaby"
    
    print("[OK] OrnClient instanciado com sucesso")
    return True


if __name__ == "__main__":
    asyncio.run(self_test_loopback())