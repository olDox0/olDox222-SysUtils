# -*- coding: utf-8 -*-
"""F0-FORMAL T1-T6: paths únicos, doctor, provision, contrato schema, handler sem literais."""
import re, shutil, subprocess, sys, time
from pathlib import Path

REPO = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj")
STAMP = time.strftime("%Y%m%d_%H%M%S")

def backup(p: Path):
    if p.exists():
        shutil.copy2(p, p.with_suffix(p.suffix + f".bak_{STAMP}"))

# ── T1: paths.py (fonte única) ────────────────────────────────────────────
PATHS = REPO / "doxcom_sys" / "utils" / "paths.py"
PATHS.write_text('''# doxcom_sys/utils/paths.py
"""F0-FORMAL T1 — fonte única de verdade para paths/ports do nó doxcom.
Regra Ma'at: nenhum outro módulo escreve literais absolutos com username
ou portas; tudo se resolve aqui (env > home > default).
"""
from __future__ import annotations

import os
from pathlib import Path

_ENV_HOME = "DOXCOM_HOME"
_ENV_DATA_PORT = "DOXCOM_DATA_PORT"
_ENV_DISC_PORT = "DOXCOM_DISCOVERY_PORT"

_DEFAULT_DATA_PORT = 47881
_DEFAULT_DISCOVERY_PORT = 47880


def home_dir() -> Path:
    override = os.environ.get(_ENV_HOME)
    if override:
        return Path(override)
    return Path.home() / ".doxoade" / "doxcom"


def storage_dir() -> Path:
    return home_dir()


def received_dir() -> Path:
    return storage_dir() / "received"


def temp_dir() -> Path:
    return storage_dir() / "in_flight"


def identity_file() -> Path:
    return storage_dir() / "identity.json"


def relay_ipc_dir() -> Path:
    return storage_dir() / "orn_relay"


def contract_path() -> Path:
    return Path.home() / ".doxoade" / "orn_panel.json"


def repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / ".git").exists():
            return parent
    return here.parents[3]


def data_port() -> int:
    try:
        return int(os.environ.get(_ENV_DATA_PORT, _DEFAULT_DATA_PORT))
    except ValueError:
        return _DEFAULT_DATA_PORT


def discovery_port() -> int:
    try:
        return int(os.environ.get(_ENV_DISC_PORT, _DEFAULT_DISCOVERY_PORT))
    except ValueError:
        return _DEFAULT_DISCOVERY_PORT


if __name__ == "__main__":
    print(f"home      : {home_dir()}")
    print(f"storage   : {storage_dir()}")
    print(f"identity  : {identity_file()}")
    print(f"contract  : {contract_path()}")
    print(f"repo_root : {repo_root()}")
    print(f"ports     : data={data_port()} discovery={discovery_port()}")
''', encoding="utf-8")
print("[T1] paths.py criado")

# ── T1: config.py doxcom delega; config.py doxney vira alias ──────────────
CFG = REPO / "doxcom_sys" / "config.py"
backup(CFG)
CFG.write_text('''# doxcom_sys/config.py
"""Configurações globais — delega para utils.paths (fonte única, F0-FORMAL T1)."""
import os
from pathlib import Path

from doxcom_sys.utils.paths import (
    storage_dir, received_dir, temp_dir, data_port, discovery_port,
)

MAX_FILE_SIZE_BYTES = 100 * 1024 * 1024
CHUNK_SIZE_BYTES = 256 * 1024

DEFAULT_DISCOVERY_PORT = discovery_port()
DEFAULT_DATA_PORT = data_port()

BASE_DIR = storage_dir()
STORAGE_DIR = BASE_DIR
RECEIVED_DIR = received_dir()
TEMP_DIR = temp_dir()

MAGIC_BYTES = b"DOXN"


def ensure_storage():
    """Garante a existência das pastas seguras."""
    RECEIVED_DIR.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    ensure_storage()
    assert MAX_FILE_SIZE_BYTES == 104857600
    print(f"[OK] Configurações validadas. Storage preparado em: {STORAGE_DIR}")
''', encoding="utf-8")

CFGN = REPO / "doxney_sys" / "config.py"
backup(CFGN)
CFGN.write_text('''# doxney_sys/config.py — alias do config doxcom (fonte única, F0-FORMAL T1)
from doxcom_sys.config import (  # noqa: F401
    MAX_FILE_SIZE_BYTES, CHUNK_SIZE_BYTES,
    DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT,
    BASE_DIR, STORAGE_DIR, RECEIVED_DIR, TEMP_DIR,
    MAGIC_BYTES, ensure_storage,
)
''', encoding="utf-8")
print("[T1] config.py (doxcom + doxney) delegando para paths")

# ── T4: contract.py (schema) ──────────────────────────────────────────────
CONTRACT = REPO / "doxcom_sys" / "core" / "contract.py"
CONTRACT.write_text('''# doxcom_sys/core/contract.py
"""F0-FORMAL T4 — schema e carga do contrato ORN (orn_panel.json). Sem exceções."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from doxcom_sys.utils.paths import contract_path

REQUIRED_FIELDS = {"python": str, "bridge": str, "workdir": str}
OPTIONAL_FIELDS = {"direct": bool, "orn": str, "mode": str, "host_codename": str}


def load_contract(path: Path | None = None) -> tuple[dict[str, Any] | None, list[str]]:
    """Retorna (cfg, erros). Nunca lança."""
    p = path or contract_path()
    if not p.exists():
        return None, [f"CONTRACT_MISSING: {p}"]
    try:
        raw = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        return None, [f"CONTRACT_INVALID_JSON: {e}"]
    if not isinstance(raw, dict):
        return None, ["CONTRACT_INVALID: raiz não é objeto"]
    errors = []
    for field, ftype in REQUIRED_FIELDS.items():
        val = raw.get(field)
        if not isinstance(val, ftype) or not val:
            errors.append(f"CONTRACT_INVALID: campo '{field}' ausente/tipo errado")
        elif not Path(val).exists():
            errors.append(f"CONTRACT_INVALID: path '{field}' não existe: {val}")
    for field, ftype in OPTIONAL_FIELDS.items():
        val = raw.get(field)
        if val is not None and not isinstance(val, ftype):
            errors.append(f"CONTRACT_INVALID: campo '{field}' tipo errado")
    if errors:
        return None, errors
    return raw, []
''', encoding="utf-8")
print("[T4] contract.py criado")

# ── T2/T3: cmd_ops.py (doctor + provision) ────────────────────────────────
OPS = REPO / "doxcom_sys" / "cli" / "cmd_ops.py"
OPS.write_text('''# doxcom_sys/cli/cmd_ops.py
"""F0-FORMAL T2/T3 — `doxnet doctor` (auditoria) e `doxnet provision` (fixer idempotente)."""
from __future__ import annotations

import json
import socket
import sys
from pathlib import Path

import click

from doxcom_sys.utils import paths
from doxcom_sys.core import contract


def _check_storage():
    sd = paths.storage_dir()
    return sd.exists() and sd.is_dir(), f"storage: {sd}"


def _check_identity():
    f = paths.identity_file()
    if not f.exists():
        return False, "identity.json ausente"
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
        nid, cn = data.get("node_id"), data.get("codename")
        if nid and cn:
            return True, f"identity: {cn} ({nid})"
        return False, "identity.json sem node_id/codename"
    except Exception as e:
        return False, f"identity.json corrompido: {e}"


def _check_firewall():
    if sys.platform != "win32":
        return True, "firewall: N/A (não-Windows)"
    from doxcom_sys.utils.firewall import FirewallManager
    ok = FirewallManager.check_rules()
    return ok, "firewall: " + ("regras presentes" if ok else "REGRAS AUSENTES")


def _check_contract():
    cfg, errs = contract.load_contract()
    if cfg is not None:
        return True, "contrato ORN: OK"
    if errs and errs[0].startswith("CONTRACT_MISSING"):
        return True, "contrato ORN: ausente (necessário só no host ORN)"
    return False, "contrato ORN: " + "; ".join(errs)


def _check_ports():
    reps = []
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        s.connect(("127.0.0.1", paths.data_port()))
        reps.append(f"data:{paths.data_port()} LISTENING")
    except OSError:
        reps.append(f"data:{paths.data_port()} sem listener local")
    finally:
        s.close()
    return True, "portas: " + " | ".join(reps)


def _check_hardcode():
    bad = []
    root = paths.repo_root()
    for pkg in ("doxcom_sys", "doxney_sys"):
        for py in (root / pkg).rglob("*.py"):
            txt = py.read_text(encoding="utf-8", errors="ignore")
            if "C:\\\\Users" in txt or "C:/Users" in txt:
                bad.append(str(py.relative_to(root)))
    if bad:
        return False, "hardcode 'C:\\\\Users': " + ", ".join(bad)
    return True, "hardcode: nenhum em doxcom_sys/doxney_sys"


@click.command("doctor", help="Auditoria read-only do nó doxcom (storage/identity/firewall/contrato/portas/hardcode).")
def doctor():
    checks = [_check_storage(), _check_identity(), _check_firewall(),
              _check_contract(), _check_ports(), _check_hardcode()]
    fails = 0
    for ok, msg in checks:
        click.secho(f"  {'✔' if ok else '✖'} {msg}", fg="green" if ok else "red")
        fails += (0 if ok else 1)
    if fails:
        click.secho(f"\\n🩺 doctor: {fails} pendência(s). Rode: sysutils doxnet provision", fg="yellow")
        sys.exit(2)
    click.secho("\\n🩺 doctor: nó saudável.", fg="green")


@click.command("provision", help="Fixer idempotente: storage, identity, firewall (UAC), dirs do relay.")
@click.option("--name", "-n", "custom_name", default=None, help="Pina o codinome do nó.")
def provision(custom_name):
    from doxcom_sys.config import ensure_storage
    ensure_storage()
    paths.relay_ipc_dir().mkdir(parents=True, exist_ok=True)
    click.secho(f"  ✔ storage: {paths.storage_dir()}", fg="green")

    from doxcom_sys.core.identity import NodeIdentity
    ident = NodeIdentity.load_or_create(custom_name=custom_name)
    click.secho(f"  ✔ identity: {ident.codename} ({ident.node_id})", fg="green")

    if sys.platform == "win32":
        from doxcom_sys.utils.firewall import FirewallManager
        from doxcom_sys.utils.elevation import is_admin, elevate
        if FirewallManager.check_rules():
            click.secho("  ✔ firewall: regras já presentes", fg="green")
        elif not is_admin():
            click.secho("  ⚠ firewall: elevando via UAC...", fg="yellow")
            elevate(["doxnet", "provision"])
            click.echo("  conclua o UAC; re-rode provision se necessário")
        else:
            ok, msg = FirewallManager.apply_rules()
            click.secho(f"  {'✔' if ok else '✖'} firewall: {msg}", fg="green" if ok else "red")
    click.secho("\\n🛠️ provision: completo (idempotente). Valide: sysutils doxnet doctor", fg="cyan")


def register_ops(group):
    group.add_command(doctor)
    group.add_command(provision)
''', encoding="utf-8")
print("[T2/T3] cmd_ops.py criado (doctor + provision)")

# ── registra ops no CLI que realmente roda (doxney) ───────────────────────
CLIN = REPO / "doxney_sys" / "cli" / "cmd_doxney.py"
src = CLIN.read_text(encoding="utf-8")
if "register_ops" not in src:
    anchor = 'if __name__ == "__main__":'
    assert src.count(anchor) == 1, f"âncora cli: {src.count(anchor)}"
    reg = ('''# F0-FORMAL T2/T3: doctor + provision (falha nunca derruba a CLI base)
try:
    from doxcom_sys.cli.cmd_ops import register_ops
    register_ops(cli)
except Exception as _ops_err:
    import sys as _sys
    print(f"[warn] ops indisponíveis: {_ops_err}", file=_sys.stderr)

''')
    backup(CLIN)
    src = src.replace(anchor, reg + anchor, 1)
    CLIN.write_text(src, encoding="utf-8")
    print("[T2/T3] register_ops injetado no cmd_doxney")

# ── T6: handler + client sem literais (contrato, ipc, SHA por repo_root) ──
H = REPO / "doxcom_sys" / "transport" / "orn_server_handler.py"
src = H.read_text(encoding="utf-8")
changed = False

pat = re.compile(r"    def _load_contract\(self\):.*?\n(?=    (?:@staticmethod|async def |def ))", re.DOTALL)
new_lc = ('''    def _load_contract(self):
        from doxcom_sys.core import contract as _ct
        cfg, _errs = _ct.load_contract()
        return cfg

''')
if pat.search(src):
    src = pat.sub(new_lc, src, count=1); changed = True

pat_ipc = re.compile(r'[ \t]*ipc = _P\(_os\.environ\.get\("USERPROFILE"\).*?orn_relay"\)\n')
if pat_ipc.search(src):
    src = pat_ipc.sub("        from doxcom_sys.utils import paths as _paths\n        ipc = _paths.relay_ipc_dir()\n", src, count=1)
    changed = True

if "self.repo_root = Path.cwd()" in src:
    src = src.replace("self.repo_root = Path.cwd()",
                      "from doxcom_sys.utils import paths as _paths\n        self.repo_root = _paths.repo_root()", 1)
    changed = True

if changed:
    backup(H)
    H.write_text(src, encoding="utf-8")
    print("[T6] handler: contrato/ipc/SHA via paths+contract")

C = REPO / "doxcom_sys" / "transfer" / "orn_client.py"
src = C.read_text(encoding="utf-8")
if "repo_root = Path.cwd()" in src:
    backup(C)
    src = src.replace("repo_root = Path.cwd()",
                      "from doxcom_sys.utils import paths as _paths\n            repo_root = _paths.repo_root()", 1)
    C.write_text(src, encoding="utf-8")
    print("[T6] orn_client: SHA via repo_root (cwd-independente)")

# ── gitignore: nunca mais .bak_* ──────────────────────────────────────────
GI = REPO / ".gitignore"
txt = GI.read_text(encoding="utf-8") if GI.exists() else ""
if "*.bak_*" not in txt:
    GI.write_text(txt.rstrip("\n") + "\n*.bak_*\n", encoding="utf-8")
    print("[T5-prep] .gitignore: + *.bak_*")

# ── validação estática ────────────────────────────────────────────────────
targets = [PATHS, CFG, CFGN, CONTRACT, OPS, CLIN, H, C]
ok = True
for t in targets:
    r = subprocess.run([sys.executable, "-m", "py_compile", str(t)], capture_output=True, text=True)
    if r.returncode != 0:
        ok = False
        print(f"❌ py_compile {t.name}: {r.stderr[:300]}")
print("[V] py_compile:", "OK" if ok else "FALHAS")

r = subprocess.run([sys.executable, "-c",
                    "import sys; sys.path.insert(0, r'%s'); "
                    "from doxcom_sys.utils import paths; "
                    "import doxcom_sys.config as c; import doxney_sys.config as n; "
                    "assert c.STORAGE_DIR == n.STORAGE_DIR == paths.storage_dir(); "
                    "print('single-source OK:', paths.storage_dir())" % REPO],
                   capture_output=True, text=True, cwd=str(REPO))
print("[V] single-source:", r.stdout.strip() or r.stderr[:300])
ok = ok and r.returncode == 0
sys.exit(0 if ok else 1)