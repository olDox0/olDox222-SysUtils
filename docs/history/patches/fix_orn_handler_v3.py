# -*- coding: utf-8 -*-
"""Fix robusto: (1) mata servidor doxnet preso; (2) reescreve handler ORN_INFER_REQ."""
import subprocess, sys, time
from pathlib import Path

# ── [1] Matar processos doxnet presos ───────────────────────────────────────
print("[1] Encerrando instâncias doxnet presas...")
subprocess.run(["taskkill", "/F", "/IM", "sysutils.exe"], capture_output=True)
subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq *Doxney*"], capture_output=True)
time.sleep(1)

# Verifica se a porta está livre
r = subprocess.run(["netstat", "-ano"], capture_output=True, text=True)
if ":47881" in r.stdout:
    print("    ⚠ Porta 47881 ainda ocupada — mate manualmente:")
    for line in r.stdout.splitlines():
        if ":47881" in line:
            print(f"       {line.strip()}")
    print("    → taskkill /F /PID <PID>")
else:
    print("    ✔ Porta 47881 livre")

# ── [2] Reescrever handler ORN_INFER_REQ ────────────────────────────────────
HANDLER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\orn_server_handler.py")
src = HANDLER.read_text(encoding="utf-8")

# Encontra o método handle_orn_infer_req e substitui TODO o corpo
import re
method_pattern = r'(    async def handle_orn_infer_req\(self, meta: dict, writer: asyncio\.StreamWriter\) -> None:.*?)(?=\n    def |\nasync def |\Z)'
match = re.search(method_pattern, src, re.DOTALL)

if not match:
    print("[2] ❌ método handle_orn_infer_req não encontrado")
    sys.exit(1)

old_method = match.group(1)

new_method = '''    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:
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
            raise'''

src = src.replace(old_method, new_method, 1)
HANDLER.write_text(src, encoding="utf-8")
print(f"[2] handle_orn_infer_req reescrito ({len(new_method)} chars)")

# ── [3] Validação ───────────────────────────────────────────────────────────
r = subprocess.run([sys.executable, "-m", "py_compile", str(HANDLER)], capture_output=True, text=True)
print(f"[3] py_compile: {'OK' if r.returncode == 0 else r.stderr}")

r2 = subprocess.run([sys.executable, "-c", "from doxcom_sys.transport.orn_server_handler import OrnServerHandler; print('OK')"],
                    capture_output=True, text=True, cwd=str(Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")))
print(f"[3] import handler: {'OK' if r2.returncode == 0 else r2.stderr[:200]}")

ok = r.returncode == 0 and r2.returncode == 0
print("\n✅ PRONTO — agora rode:" if ok else "❌ falhas")
print("   cd /d C:\\Users\\Victor Alexandre\\Documents\\Sysutils_proj")
print("   start sysutils doxnet run --name bluebaby")
print("   timeout /t 3 >nul")
print("   python test_orn_communication.py bluebaby")
sys.exit(0 if ok else 1)