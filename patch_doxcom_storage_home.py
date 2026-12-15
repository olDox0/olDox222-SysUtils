# -*- coding: utf-8 -*-
"""S1 (F0-a): storage doxcom/doxney home-based + migração de identidade + untrack git."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")
HOME_STORAGE = Path.home() / ".doxoade" / "doxcom"

OLD = 'BASE_DIR = Path(os.getcwd())\nSTORAGE_DIR = BASE_DIR / "dox_storage"'
NEW = ('# F0(a): storage home-based (cwd-independent, nunca em git)\n'
       'BASE_DIR = Path(os.environ.get("DOXCOM_HOME")\n'
       '                or (Path.home() / ".doxoade" / "doxcom"))\n'
       'STORAGE_DIR = BASE_DIR')

# ── [1] patch dos dois configs ────────────────────────────────────────────
for pkg in ("doxcom_sys", "doxney_sys"):
    cfg = REPO / pkg / "config.py"
    src = cfg.read_text(encoding="utf-8")
    if "DOXCOM_HOME" in src:
        print(f"[1] {pkg}/config.py já patcheado")
    elif src.count(OLD) == 1:
        cfg.write_text(src.replace(OLD, NEW, 1), encoding="utf-8")
        print(f"[1] {pkg}/config.py → home-based")
    else:
        print(f"[1] ❌ âncora não encontrada em {pkg}/config.py")
        sys.exit(1)

# ── [2] migração da identidade (preserva node_id/codinome) ────────────────
HOME_STORAGE.mkdir(parents=True, exist_ok=True)
old_id = REPO / "dox_storage" / "identity.json"
new_id = HOME_STORAGE / "identity.json"
if old_id.exists() and not new_id.exists():
    shutil.copy2(old_id, new_id)
    print(f"[2] identity migrada: {old_id.name} → {new_id}")
elif new_id.exists():
    print(f"[2] identity já existe em {new_id}")
else:
    print("[2] ⚠ nenhuma identity encontrada — será criada no primeiro load_or_create")

# ── [3] git: untrack dox_storage + gitignore ──────────────────────────────
gi = REPO / ".gitignore"
txt = gi.read_text(encoding="utf-8") if gi.exists() else ""
if "dox_storage/" not in txt:
    gi.write_text(txt.rstrip("\n") + "\ndox_storage/\n", encoding="utf-8")
    print("[3] .gitignore: + dox_storage/")
r = subprocess.run(["git", "-C", str(REPO), "ls-files", "dox_storage"],
                   capture_output=True, text=True)
if r.stdout.strip():
    subprocess.run(["git", "-C", str(REPO), "rm", "-r", "--cached", "-f", "dox_storage"],
                   capture_output=True, text=True)
    print("[3] dox_storage removido do index (untracked)")
else:
    print("[3] dox_storage já untracked")

# ── [4] validação: STORAGE_DIR idêntico em 2 cwds diferentes ──────────────
PROBE = ("import sys; sys.path.insert(0, r'%s'); "
         "from %s.config import STORAGE_DIR; print(STORAGE_DIR)")
ok = True
for pkg in ("doxcom_sys", "doxney_sys"):
    vals = []
    for cwd in (REPO, Path(tempfile.gettempdir())):
        r = subprocess.run([sys.executable, "-c", PROBE % (REPO, pkg)],
                           capture_output=True, text=True, cwd=str(cwd))
        vals.append(r.stdout.strip())
    same = vals[0] == vals[1] and vals[0] != ""
    ok = ok and same
    print(f"[4] {pkg}: cwd-independente={'OK' if same else 'FALHOU'} {vals[0]}")

# ── [5] identidade legível no novo domicílio ──────────────────────────────
if new_id.exists():
    data = json.loads(new_id.read_text(encoding="utf-8"))
    print(f"[5] identity: codename={data.get('codename')} node_id={data.get('node_id')}")
else:
    print("[5] ⚠ identity ausente (será criada no próximo run)")

print("\n✅ S1 aplicado" if ok else "\n❌ S1 com falhas")
sys.exit(0 if ok else 1)