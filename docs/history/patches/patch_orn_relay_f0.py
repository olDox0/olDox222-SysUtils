# -*- coding: utf-8 -*-
"""F0: storage home-based + dox_storage fora do git + identity regenerada."""
import subprocess, sys
from pathlib import Path

SYSU = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")
CFG  = SYSU / "doxcom_sys" / "config.py"

# ── [1] config.py: storage home-based (cwd-independente) ─────────────────
src = CFG.read_text(encoding="utf-8")
old = 'BASE_DIR = Path(os.getcwd())\nSTORAGE_DIR = BASE_DIR / "dox_storage"'
new = ('# F0(a): storage home-based (cwd-independent, nunca em git)\n'
       'BASE_DIR = Path(os.environ.get("DOXCOM_HOME")\n'
       '                or (Path.home() / ".doxoade" / "doxcom"))\n'
       'STORAGE_DIR = BASE_DIR')
if "DOXCOM_HOME" not in src:
    assert src.count(old) == 1, f"âncora config: {src.count(old)}"
    CFG.write_text(src.replace(old, new, 1), encoding="utf-8")
    print("[1] config.py: STORAGE_DIR -> ~/.doxoade/doxcom (override DOXCOM_HOME)")
else:
    print("[1] config.py já patcheado")

# ── [2] .gitignore ────────────────────────────────────────────────────────
gi = SYSU / ".gitignore"
txt = gi.read_text(encoding="utf-8") if gi.exists() else ""
if "dox_storage/" not in txt:
    gi.write_text(txt.rstrip("\n") + "\ndox_storage/\n", encoding="utf-8")
    print("[2] .gitignore: + dox_storage/")
else:
    print("[2] .gitignore já cobre")

# ── [3] untrack (unmerged de dox_storage vira remoção — resolve o conflito) ─
r = subprocess.run(["git", "-C", str(SYSU), "rm", "-r", "--cached", "-f", "dox_storage"],
                   capture_output=True, text=True)
print(f"[3] git rm --cached dox_storage: rc={r.returncode} {r.stderr.strip()[:200]}")

# ── [4] sobrou unmerged? ──────────────────────────────────────────────────
st = subprocess.run(["git", "-C", str(SYSU), "status", "--porcelain"],
                    capture_output=True, text=True)
unmerged = [l for l in st.stdout.splitlines() if l[:2] in ("UU", "AA", "DD", "AU", "UA")]
if unmerged:
    print("[4] ⚠ unmerged restante (resolva antes de commitar):")
    for l in unmerged[:10]:
        print("   ", l)
else:
    print("[4] nenhum unmerged restante")

# ── [5] identity nova no home (o JSON corrompido vira órfão inerte) ───────
code = (
    "import sys; sys.path.insert(0, r'%s');"
    "from doxcom_sys.core.identity import NodeIdentity;"
    "i = NodeIdentity.load_or_create();"
    "print('identity:', i.codename, i.node_id)"
) % SYSU
r2 = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
print(f"[5] {r2.stdout.strip() or r2.stderr.strip()[:300]}")
print("\n✅ F0(a/b) aplicado.")