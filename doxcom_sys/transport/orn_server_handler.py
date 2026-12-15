# doxcom_sys/transport/orn_server_handler.py
"""Handler ORN para o NodeServer: processa ORN_HELLO e ORN_INFER_REQ."""
import asyncio
import json
import time
from pathlib import Path
from typing import Optional

from doxcom_sys.core.sha_handshake import compute_repo_sha, verify_sha_match
from doxcom_sys.transport.framing import FramingProtocol, MsgType
import socket  # ← Fix: import no topo para asyncio.to_thread


class OrnServerHandler:
    """Handler de requisições ORN no servidor."""
    
    def __init__(self):
        from doxcom_sys.utils import paths as _paths
        self.repo_root = _paths.repo_root()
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
        """Processa ORN_INFER_REQ — TCP direto para orn-server (127.0.0.1:8371)."""
        import json as _json, socket as _socket
        req_id = meta.get("req_id", "unknown")
        prompt = meta.get("prompt", "")
        max_tokens = meta.get("max_tokens", 256)
        timeout_s = meta.get("timeout_s", 120)
        print(f"[ORN] REQ {req_id}: prompt={len(prompt)} chars, max_tokens={max_tokens}")
        t0 = time.time()
        try:
            payload = _json.dumps({"prompt": prompt, "max_tokens": max_tokens}).encode("utf-8") + b"\n"
            resp = await asyncio.to_thread(self._tcp_query, payload, timeout_s)
            elapsed = time.time() - t0
            if resp is None:
                err_meta = {"req_id": req_id, "code": "SERVER_OFFLINE",
                            "msg": "orn-server (8371) não respondeu"}
                frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
            elif isinstance(resp, dict) and resp.get("error"):
                err_meta = {"req_id": req_id, "code": "SERVER_ERROR",
                            "msg": str(resp["error"])[:200]}
                frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
            else:
                text = ""
                if isinstance(resp, dict):
                    text = resp.get("output") or resp.get("text") or ""
                else:
                    text = str(resp)
                if not text:
                    err_meta = {"req_id": req_id, "code": "EMPTY_RESPONSE",
                                "msg": "orn-server retornou resposta vazia"}
                    frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
                else:
                    resp_meta = {"req_id": req_id, "text": text,
                                 "elapsed_s": round(elapsed, 3),
                                 "tokens": resp.get("usage", {}).get("completion_tokens", 0)
                                            if isinstance(resp, dict) else 0}
                    frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_RESP, resp_meta)
                    print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")
            writer.write(frame)
            await writer.drain()
        except Exception as e:
            elapsed = time.time() - t0
            err_meta = {"req_id": req_id, "code": "HANDLER_ERROR",
                        "msg": f"{type(e).__name__}: {e}"[:200]}
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
            writer.write(frame)
            await writer.drain()
            print(f"[ORN] ERR {req_id} após {elapsed:.2f}s: {e}")

    def _tcp_query(self, payload: bytes, timeout_s: float):
        """Cliente TCP mínimo para orn-server (reimplementa server_client._raw_query)."""
        import socket, json  # imports locais — método roda em thread separada
        HOST, PORT = "127.0.0.1", 8371
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout_s)
                s.connect((HOST, PORT))
                s.sendall(payload)
                s.shutdown(socket.SHUT_WR)
                chunks = []
                while True:
                    chunk = s.recv(65536)
                    if not chunk:
                        break
                    chunks.append(chunk)
                raw = b"".join(chunks)
                if not raw:
                    return None
                return json.loads(raw.decode("utf-8", errors="replace"))
        except socket.timeout:
            raise TimeoutError(f"orn-server timeout após {timeout_s}s")
        except ConnectionRefusedError:
            return None
        except Exception:
            raise
    def _tcp_query(self, payload: bytes, timeout_s: float) -> dict | None:
        """Cliente TCP mínimo para orn-server (reimplementa server_client._raw_query)."""
        HOST, PORT = "127.0.0.1", 8371
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout_s)
                s.connect((HOST, PORT))
                s.sendall(payload)
                s.shutdown(socket.SHUT_WR)
                chunks = []
                while True:
                    chunk = s.recv(65536)
                    if not chunk:
                        break
                    chunks.append(chunk)
                raw = b"".join(chunks)
                if not raw:
                    return None
                import json as _j
                return _j.loads(raw.decode("utf-8", errors="replace"))
        except socket.timeout:
            raise TimeoutError(f"orn-server timeout após {timeout_s}s")
        except ConnectionRefusedError:
            return None
        except Exception:
            raise