# -*- coding: utf-8 -*-
"""F2: handler ORN_INFER_REQ real — TCP direto para orn-server (8371)."""
import shutil, subprocess, sys, time
from pathlib import Path

HANDLER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\orn_server_handler.py")
src = HANDLER.read_text(encoding="utf-8")
bak = HANDLER.with_suffix(f".bak_{time.strftime('%Y%m%d_%H%M%S')}")
shutil.copy2(HANDLER, bak)

OLD_INFER = '''    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:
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
        await writer.drain()'''

NEW_INFER = '''    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:
        """Processa ORN_INFER_REQ — TCP direto para orn-server (127.0.0.1:8371)."""
        import json as _json, socket as _socket
        req_id = meta.get("req_id", "unknown")
        prompt = meta.get("prompt", "")
        max_tokens = meta.get("max_tokens", 256)
        timeout_s = meta.get("timeout_s", 120)
        print(f"[ORN] REQ {req_id}: prompt={len(prompt)} chars, max_tokens={max_tokens}")
        t0 = time.time()
        try:
            payload = _json.dumps({"prompt": prompt, "max_tokens": max_tokens}).encode("utf-8") + b"\\n"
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
            writer.write(frame)
            await writer.drain()
            print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")
        except Exception as e:
            elapsed = time.time() - t0
            err_meta = {"req_id": req_id, "code": "HANDLER_ERROR",
                        "msg": f"{type(e).__name__}: {e}"[:200]}
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
            writer.write(frame)
            await writer.drain()
            print(f"[ORN] ERR {req_id} após {elapsed:.2f}s: {e}")

    def _tcp_query(self, payload: bytes, timeout_s: float) -> dict | None:
        """Cliente TCP mínimo para orn-server (reimplementa server_client._raw_query)."""
        HOST, PORT = "127.0.0.1", 8371
        try:
            with _socket.socket(_socket.AF_INET, _socket.SOCK_STREAM) as s:
                s.settimeout(timeout_s)
                s.connect((HOST, PORT))
                s.sendall(payload)
                s.shutdown(_socket.SHUT_WR)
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
        except _socket.timeout:
            raise TimeoutError(f"orn-server timeout após {timeout_s}s")
        except ConnectionRefusedError:
            return None
        except Exception:
            raise'''

if OLD_INFER not in src:
    print("❌ âncora handle_orn_infer_req não encontrada")
    sys.exit(1)

src = src.replace(OLD_INFER, NEW_INFER, 1)
HANDLER.write_text(src, encoding="utf-8")
print("[1] handler ORN_INFER_REQ → TCP direto para 127.0.0.1:8371")

r = subprocess.run([sys.executable, "-m", "py_compile", str(HANDLER)], capture_output=True, text=True)
print(f"[2] py_compile: {'OK' if r.returncode == 0 else r.stderr}")

r2 = subprocess.run([sys.executable, "-c", "from doxcom_sys.transport.orn_server_handler import OrnServerHandler; print('OK')"],
                    capture_output=True, text=True)
print(f"[2] import handler: {'OK' if r2.returncode == 0 else r2.stderr[:200]}")

ok = r.returncode == 0 and r2.returncode == 0
print("\n✅ F2 aplicada" if ok else "❌ falhas")
sys.exit(0 if ok else 1)