# doxcom_sys/transport/orn_server_handler.py
"""Handler ORN para o NodeServer: processa ORN_HELLO e ORN_INFER_REQ."""
import asyncio
import json
import time
from pathlib import Path
from typing import Optional

from doxcom_sys.core.sha_handshake import compute_repo_sha, verify_sha_match
from doxcom_sys.transport.framing import FramingProtocol, MsgType


class OrnServerHandler:
    """Handler de requisições ORN no servidor."""
    
    def __init__(self):
        self.repo_root = Path.cwd()
        self.local_sha: Optional[str] = None
        self._pending_requests = {}  # req_id → asyncio.Future
    
    def get_local_sha(self) -> str:
        """Lazy-load do SHA local."""
        if self.local_sha is None:
            try:
                self.local_sha = compute_repo_sha(self.repo_root)
            except Exception:
                self.local_sha = "unknown"
        return self.local_sha
    
    async def handle_orn_hello(self, meta: dict, writer: asyncio.StreamWriter) -> None:
        """Processa ORN_HELLO e envia ORN_HELLO_ACK."""
        remote_sha = meta.get("sha256", "")
        local_sha = self.get_local_sha()
        sha_ok = verify_sha_match(local_sha, remote_sha)
        
        ack_meta = {
            "sha_ok": sha_ok,
            "remote_sha": local_sha,
            "model_alias": "qwen2.5-coder-q2k",
            "server_online": True,
            "n_ctx": 4096
        }
        
        frame = FramingProtocol.encode_frame(MsgType.ORN_HELLO_ACK, ack_meta)
        writer.write(frame)
        await writer.drain()
        
        if not sha_ok:
            print(f"[ORN] SHA drift detectado: local={local_sha[:16]}... remoto={remote_sha[:16]}...")
    
    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:
        """Processa ORN_INFER_REQ e envia ORN_INFER_RESP ou ORN_INFER_ERR."""
        req_id = meta.get("req_id", "unknown")
        prompt = meta.get("prompt", "")
        max_tokens = meta.get("max_tokens", 256)
        
        print(f"[ORN] REQ {req_id}: prompt={len(prompt)} chars, max_tokens={max_tokens}")
        
        # TODO: Integrar com orn-server (F2)
        # Por enquanto, retorna erro "NOT_IMPLEMENTED"
        err_meta = {
            "req_id": req_id,
            "code": "NOT_IMPLEMENTED",
            "msg": "Handler ORN_INFER_REQ ainda não integrado com orn-server"
        }
        frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
        writer.write(frame)
        await writer.drain()