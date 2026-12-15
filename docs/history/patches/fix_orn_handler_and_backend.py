# -*- coding: utf-8 -*-
"""Fix duplo: (1) Handler ORN com imports no topo; (2) Backend nativo desativado."""
import shutil, subprocess, sys, time
from pathlib import Path

# ── [1] Fix do handler ORN (Sysutils_proj) ─────────────────────────────────
HANDLER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\orn_server_handler.py")
src = HANDLER.read_text(encoding="utf-8")

# Adiciona imports no topo do arquivo (após os imports existentes)
if "import socket" not in src.split("class OrnServerHandler")[0]:
    # Encontra a linha "import asyncio" e adiciona socket/json depois
    old = "import asyncio\nimport json\nimport time\nfrom pathlib import Path\nfrom typing import Optional\n\nfrom doxcom_sys.core.sha_handshake import compute_repo_sha, verify_sha_match\nfrom doxcom_sys.transport.framing import FramingProtocol, MsgType"
    new = old + "\nimport socket  # ← Fix: import no topo para asyncio.to_thread"
    if old in src:
        src = src.replace(old, new, 1)
        print("[1] imports socket/json adicionados no topo do handler")
    else:
        print("[1] ⚠ âncora de imports não encontrada — adicionando no topo absoluto")
        src = "import socket\nimport json\n" + src

# Remove os imports locais do _tcp_query (já estão no topo)
old_local = "    import socket, json  # imports locais — método roda em thread separada\n"
if old_local in src:
    src = src.replace(old_local, "", 1)
    print("[1] imports locais removidos do _tcp_query")

bak = HANDLER.with_suffix(f".bak_{time.strftime('%Y%m%d_%H%M%S')}")
shutil.copy2(HANDLER, bak)
HANDLER.write_text(src, encoding="utf-8")

r = subprocess.run([sys.executable, "-m", "py_compile", str(HANDLER)], capture_output=True, text=True)
print(f"[1] py_compile handler: {'OK' if r.returncode == 0 else r.stderr}")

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
r2 = subprocess.run([sys.executable, "-c", "from doxcom_sys.transport.orn_server_handler import OrnServerHandler; print('OK')"],
                    capture_output=True, text=True, cwd=str(Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")))
print(f"[3] import handler: {'OK' if r2.returncode == 0 else r2.stderr[:200]}")

ok = r.returncode == 0 and r2.returncode == 0
print("\n✅ PRONTO — reinicie o servidor e o orn-server" if ok else "❌ falhas")
sys.exit(0 if ok else 1)