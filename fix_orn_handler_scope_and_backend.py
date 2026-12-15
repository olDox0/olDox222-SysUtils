# -*- coding: utf-8 -*-
"""Fix duplo: (1) escopo de 'text' no handler; (2) desativa backend nativo do orn-server."""
import shutil, subprocess, sys, time
from pathlib import Path

# ── [1] Fix do handler ORN (Sysutils_proj) ─────────────────────────────────
HANDLER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\orn_server_handler.py")
src = HANDLER.read_text(encoding="utf-8")

# Bug: o print final usa 'text' que só existe no bloco else
# Fix: inicializar text="" no topo e mover o print para dentro do bloco de sucesso
old_print = '            print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")'
new_print = '            print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")'

# Encontra o bloco problemático e reestrutura
old_block = '''        if resp is None:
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
        print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")'''

new_block = '''        text = ""
        if resp is None:
            err_meta = {"req_id": req_id, "code": "SERVER_OFFLINE",
                        "msg": "orn-server (8371) não respondeu"}
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
        elif isinstance(resp, dict) and resp.get("error"):
            err_meta = {"req_id": req_id, "code": "SERVER_ERROR",
                        "msg": str(resp["error"])[:200]}
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, err_meta)
        else:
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
        await writer.drain()'''

if old_block in src:
    src = src.replace(old_block, new_block, 1)
    HANDLER.write_text(src, encoding="utf-8")
    print("[1] handler: escopo de 'text' corrigido")
else:
    print("[1] ⚠ bloco não encontrado — já corrigido ou estrutura diferente")

# ── [2] Desativar backend nativo no ORN_proj ───────────────────────────────
ORN_DLL = Path(r"C:\Users\Victor Alexandre\Documents\ORN_proj\native\orn.dll")
if ORN_DLL.exists():
    disabled = ORN_DLL.with_suffix(".dll.disabled")
    if disabled.exists():
        disabled.unlink()
    ORN_DLL.rename(disabled)
    print(f"[2] orn.dll renomeado para orn.dll.disabled (backend nativo desativado)")
else:
    print("[2] orn.dll não encontrado (já está usando backend Python)")

# ── [3] Validar ───────────────────────────────────────────────────────────
r = subprocess.run([sys.executable, "-m", "py_compile", str(HANDLER)], capture_output=True, text=True)
print(f"[3] py_compile handler: {'OK' if r.returncode == 0 else r.stderr}")

r2 = subprocess.run([sys.executable, "-c", "from doxcom_sys.transport.orn_server_handler import OrnServerHandler; print('OK')"],
                    capture_output=True, text=True, cwd=str(Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")))
print(f"[3] import handler: {'OK' if r2.returncode == 0 else r2.stderr[:200]}")

ok = r.returncode == 0 and r2.returncode == 0
print("\n✅ PRONTO — reinicie o orn-server e reteste" if ok else "❌ falhas")
sys.exit(0 if ok else 1)