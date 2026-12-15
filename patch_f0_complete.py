# -*- coding: utf-8 -*-
"""F0 completo: MsgTypes ORN_* no doxney_sys + doctor/provision no CLI."""
import subprocess, sys
from pathlib import Path

REPO = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")

# ── [1] MsgTypes ORN_* no doxney_sys/transport/framing.py ────────────────
FRAMING = REPO / "doxney_sys" / "transport" / "framing.py"
src = FRAMING.read_text(encoding="utf-8")
if "ORN_HELLO = 10" not in src:
    old = "ERROR = 99"
    new = """ERROR = 99
    
    # ── ORN_RELAY (10-14) ────────────────────────────────────────────────
    ORN_HELLO = 10
    ORN_HELLO_ACK = 11
    ORN_INFER_REQ = 12
    ORN_INFER_RESP = 13
    ORN_INFER_ERR = 14"""
    assert src.count(old) == 1, f"âncora: {src.count(old)}"
    FRAMING.write_text(src.replace(old, new, 1), encoding="utf-8")
    print("[1] doxney_sys/framing.py: MsgTypes ORN_* adicionados")
else:
    print("[1] doxney_sys/framing.py: já tem MsgTypes ORN_*")

# ── [2] register_ops no doxney_sys/cli/cmd_doxney.py ─────────────────────
CLI = REPO / "doxney_sys" / "cli" / "cmd_doxney.py"
src = CLI.read_text(encoding="utf-8")
if "register_ops" not in src:
    anchor = 'if __name__ == "__main__":'
    assert src.count(anchor) == 1, f"âncora cli: {src.count(anchor)}"
    inject = """# F0-FORMAL: doctor + provision
try:
    from doxcom_sys.cli.cmd_ops import register_ops
    register_ops(cli)
except Exception as _ops_err:
    import sys as _sys
    print(f"[warn] ops indisponíveis: {_ops_err}", file=_sys.stderr)

"""
    CLI.write_text(src.replace(anchor, inject + anchor, 1), encoding="utf-8")
    print("[2] doxney_sys/cli: register_ops injetado")
else:
    print("[2] doxney_sys/cli: register_ops já presente")

# ── [3] Validação ────────────────────────────────────────────────────────
r1 = subprocess.run([sys.executable, "-m", "py_compile", str(FRAMING)], capture_output=True, text=True)
r2 = subprocess.run([sys.executable, "-m", "py_compile", str(CLI)], capture_output=True, text=True)
print(f"[3] py_compile framing: {'OK' if r1.returncode == 0 else r1.stderr}")
print(f"[3] py_compile cli: {'OK' if r2.returncode == 0 else r2.stderr}")

r3 = subprocess.run([sys.executable, "-c",
    "from doxney_sys.transport.framing import MsgType; print('ORN_HELLO =', MsgType.ORN_HELLO)"],
    capture_output=True, text=True, cwd=str(REPO))
print(f"[3] MsgType check: {r3.stdout.strip() or r3.stderr[:200]}")

ok = r1.returncode == 0 and r2.returncode == 0 and r3.returncode == 0
print("\n✅ PRONTO — commit + push, depois pull no Amaranth" if ok else "❌ falhas")
sys.exit(0 if ok else 1)