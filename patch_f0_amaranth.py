# -*- coding: utf-8 -*-
"""F0 no Amaranth: storage home-based + identity migrada."""
import shutil, subprocess, sys
from pathlib import Path

REPO = Path.cwd()
HOME_STORAGE = Path.home() / ".doxoade" / "doxcom"

# [1] patch config.py (ambos os packages)
OLD = 'BASE_DIR = Path(os.getcwd())\nSTORAGE_DIR = BASE_DIR / "dox_storage"'
NEW = ('BASE_DIR = Path(os.environ.get("DOXCOM_HOME")\n'
       '                or (Path.home() / ".doxoade" / "doxcom"))\n'
       'STORAGE_DIR = BASE_DIR')

for pkg in ("doxcom_sys", "doxcom_sys.doxney_sys"):
    cfg = REPO / pkg / "config.py"
    src = cfg.read_text(encoding="utf-8")
    if "DOXCOM_HOME" not in src and OLD in src:
        cfg.write_text(src.replace(OLD, NEW, 1), encoding="utf-8")
        print(f"[1] {pkg}/config.py → home-based")

# [2] .gitignore
gi = REPO / ".gitignore"
txt = gi.read_text(encoding="utf-8") if gi.exists() else ""
if "dox_storage/" not in txt:
    gi.write_text(txt.rstrip("\n") + "\ndox_storage/\n", encoding="utf-8")

# [3] untrack
subprocess.run(["git", "rm", "-r", "--cached", "-f", "dox_storage"], capture_output=True)

# [4] migrar identity
HOME_STORAGE.mkdir(parents=True, exist_ok=True)
old_id = REPO / "dox_storage" / "identity.json"
new_id = HOME_STORAGE / "identity.json"
if old_id.exists() and not new_id.exists():
    shutil.copy2(old_id, new_id)
    print("[4] identity migrada")

print("✅ F0 aplicado — rode: sysutils doxnet doctor")
