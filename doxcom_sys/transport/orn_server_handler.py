# doxcom_sys/transport/orn_server_handler.py
"""Handler ORN para o NodeServer: processa ORN_HELLO e ORN_INFER_REQ.

Fonte única de caminhos: contrato = paths.contract_path() (via core.contract),
IPC do relay = paths.relay_ipc_dir(). Nenhum caminho próprio aqui (Ma'at / C2).
"""
import asyncio
import subprocess
import time
import uuid
from typing import Optional

from doxcom_sys.core import contract
from doxcom_sys.core.sha_handshake import compute_repo_sha, verify_sha_match
from doxcom_sys.transport.framing import FramingProtocol, MsgType
from doxcom_sys.utils import paths


class OrnServerHandler:
    """Handler de requisições ORN no servidor."""

    MODEL_ALIAS = "qwen2.5-coder-q2k"
    N_CTX = 4096
    MAX_PROMPT_BYTES = 256 * 1024   # blitzplan: prompt <= 256KB (risco "LAN saturada")

    def __init__(self):
        self.repo_root = paths.repo_root()
        self.local_sha: Optional[str] = None

    def get_local_sha(self) -> str:
        """Commit id local (lazy). String vazia = indisponível (sem .git)."""
        if self.local_sha is None:
            try:
                self.local_sha = compute_repo_sha(self.repo_root)
            except Exception:
                self.local_sha = ""
        return self.local_sha

    async def handle_orn_hello(self, meta: dict, writer: asyncio.StreamWriter) -> None:
        """Processa ORN_HELLO e envia ORN_HELLO_ACK."""
        remote_sha = meta.get("sha256", "")
        local_sha = self.get_local_sha()

        if not local_sha:
            ack_meta = {"sha_ok": False, "error": "SHA_UNAVAILABLE", "remote_sha": "",
                        "model_alias": self.MODEL_ALIAS, "server_online": True, "n_ctx": self.N_CTX}
            print("[ORN] SHA_UNAVAILABLE: host sem .git legível")
        else:
            sha_ok = verify_sha_match(local_sha, remote_sha)
            ack_meta = {"sha_ok": sha_ok, "remote_sha": local_sha,
                        "model_alias": self.MODEL_ALIAS, "server_online": True, "n_ctx": self.N_CTX}
            if not sha_ok:
                print(f"[ORN] SHA drift detectado: local={local_sha[:16]}... remoto={remote_sha[:16]}...")

        writer.write(FramingProtocol.encode_frame(MsgType.ORN_HELLO_ACK, ack_meta))
        await writer.drain()

    @staticmethod
    def _cleanup(*files):
        for p in files:
            try:
                p.unlink(missing_ok=True)
            except Exception:
                pass

    async def _bridge_query(self, prompt, max_tokens, timeout_s, req_id):
        """Spawn bridge --direct em subprocess isolado (segfault morre lá, não aqui).
        Retorna (text, None, None) ou (None, code, msg)."""
        cfg, errs = contract.load_contract()
        if cfg is None:
            return None, "SERVER_OFFLINE", f"contrato orn_panel.json ausente/incompleto: {errs[0]}"[:200]

        ipc = paths.relay_ipc_dir()
        ipc.mkdir(parents=True, exist_ok=True)
        tag = f"{req_id}_{uuid.uuid4().hex[:8]}"
        req_f, resp_f = ipc / f"req_{tag}.txt", ipc / f"resp_{tag}.txt"
        req_f.write_text(prompt, encoding="utf-8")
        resp_f.unlink(missing_ok=True)

        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        try:
            proc = await asyncio.create_subprocess_exec(
                cfg["python"], cfg["bridge"],
                "--req", str(req_f), "--resp", str(resp_f),
                "--tokens", str(int(max_tokens)), "--direct",
                cwd=cfg.get("workdir") or None,
                stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL,
                creationflags=flags)
        except OSError as e:
            self._cleanup(req_f, resp_f)
            return None, "SERVER_OFFLINE", f"não foi possível iniciar o bridge: {e}"[:200]

        try:
            await asyncio.wait_for(proc.wait(), timeout=timeout_s)
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
            self._cleanup(req_f, resp_f)
            return None, "TIMEOUT", f"bridge --direct excedeu {timeout_s}s"

        text = resp_f.read_text(encoding="utf-8", errors="replace") if resp_f.exists() else ""
        self._cleanup(req_f, resp_f)
        if not text:
            return None, "INFER_CRASH", f"bridge morreu sem resposta (rc={proc.returncode})"
        if text.startswith("ERROR:"):
            return None, "SERVER_ERROR", text[6:].strip()[:200]
        return text, None, None

    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:
        """Processa ORN_INFER_REQ — relay consultante via bridge --direct."""
        req_id = meta.get("req_id", "unknown")
        prompt = meta.get("prompt", "")
        max_tokens = meta.get("max_tokens", 256)
        timeout_s = meta.get("timeout_s", 120)
        print(f"[ORN] REQ {req_id}: prompt={len(prompt)} chars, max_tokens={max_tokens}")
        t0 = time.time()
        size = len(prompt.encode("utf-8"))
        if size > self.MAX_PROMPT_BYTES:
            msg = f"prompt de {size} bytes excede o limite de {self.MAX_PROMPT_BYTES}"
            writer.write(FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, {
                "req_id": req_id, "code": "QUOTA", "msg": msg}))
            await writer.drain()
            print(f"[ORN] ERR {req_id} [QUOTA]: {msg}")
            return
        try:
            text, code, msg = await self._bridge_query(prompt, max_tokens, timeout_s, req_id)
            elapsed = time.time() - t0
            if text is not None:
                frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_RESP, {
                    "req_id": req_id, "text": text,
                    "elapsed_s": round(elapsed, 3), "tokens": 0})
                print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")
            else:
                frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, {
                    "req_id": req_id, "code": code, "msg": msg})
                print(f"[ORN] ERR {req_id} [{code}] após {elapsed:.2f}s: {msg}")
            writer.write(frame)
            await writer.drain()
        except Exception as e:
            elapsed = time.time() - t0
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, {
                "req_id": req_id, "code": "HANDLER_ERROR",
                "msg": f"{type(e).__name__}: {e}"[:200]})
            writer.write(frame)
            await writer.drain()
            print(f"[ORN] ERR {req_id} após {elapsed:.2f}s: {e}")
