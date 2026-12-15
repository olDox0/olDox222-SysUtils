# -*- coding: utf-8 -*-
"""Patch: adiciona MsgTypes ORN_* (10-14) ao doxney_sys/transport/framing.py"""
import shutil, subprocess, sys, time
from pathlib import Path

FRAMING = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxney_sys\transport\framing.py")
src = FRAMING.read_text(encoding="utf-8")

# Verifica se já tem os MsgTypes novos
if "ORN_HELLO = 10" in src:
    print("[i] MsgTypes ORN_* já presentes no doxney_sys/transport/framing.py")
    sys.exit(0)

bak = FRAMING.with_suffix(f".bak_{time.strftime('%Y%m%d_%H%M%S')}")
shutil.copy2(FRAMING, bak)

# Adiciona os novos MsgTypes após ERROR = 99
old = "ERROR = 99"
new = """ERROR = 99
    
    # ── ORN_RELAY (10-14) ────────────────────────────────────────────────
    ORN_HELLO = 10          # Handshake inicial (cliente → host)
    ORN_HELLO_ACK = 11      # Confirmação do host (host → cliente)
    ORN_INFER_REQ = 12      # Requisição de inferência (cliente → host)
    ORN_INFER_RESP = 13     # Resposta de inferência (host → cliente)
    ORN_INFER_ERR = 14      # Erro de inferência (host → cliente)"""

if old not in src:
    print(f"❌ âncora '{old}' não encontrada")
    sys.exit(1)

src = src.replace(old, new, 1)
FRAMING.write_text(src, encoding="utf-8")
print("[1] MsgTypes ORN_* (10-14) adicionados ao doxney_sys/transport/framing.py")

# Validação
r = subprocess.run([sys.executable, "-m", "py_compile", str(FRAMING)], capture_output=True, text=True)
print(f"[2] py_compile: {'OK' if r.returncode == 0 else r.stderr}")

r2 = subprocess.run([sys.executable, "-c", "from doxney_sys.transport.framing import MsgType; print('ORN_HELLO =', MsgType.ORN_HELLO)"],
                    capture_output=True, text=True)
print(f"[2] import MsgType: {r2.stdout.strip() if r2.returncode == 0 else r2.stderr[:200]}")

ok = r.returncode == 0 and r2.returncode == 0
print("\n✅ PRONTO — reinicie o servidor e reteste" if ok else "❌ falhas")
sys.exit(0 if ok else 1)