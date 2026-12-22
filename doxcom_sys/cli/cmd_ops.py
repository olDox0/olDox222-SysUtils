# doxcom_sys/cli/cmd_ops.py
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


# Montado por fragmentos: o literal inteiro aqui faria o doctor acusar a si mesmo.
_HARDCODE_NEEDLES = ("C:" + "\\Users", "C:" + "/Users")


def _check_hardcode():
    bad = []
    root = paths.repo_root()
    for pkg in ("doxcom_sys", "doxney_sys"):
        for py in (root / pkg).rglob("*.py"):
            txt = py.read_text(encoding="utf-8", errors="ignore")
            if any(n in txt for n in _HARDCODE_NEEDLES):
                bad.append(str(py.relative_to(root)))
    if bad:
        return False, "hardcode 'C:\\Users': " + ", ".join(bad)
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
        click.secho(f"\n🩺 doctor: {fails} pendência(s). Rode: sysutils doxnet provision", fg="yellow")
        sys.exit(2)
    click.secho("\n🩺 doctor: nó saudável.", fg="green")


@click.command("provision", help="Fixer idempotente: storage, identity, firewall (UAC), dirs do relay.")
@click.option("--name", "-n", "custom_name", default=None, help="Pina o codinome do nó.")
def provision(custom_name):
    from doxcom_sys.config import ensure_storage
    ensure_storage()
    paths.relay_ipc_dir().mkdir(parents=True, exist_ok=True)
    paths.panel_ipc_dir().mkdir(parents=True, exist_ok=True)   # painel Doxly (modo relay)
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
    click.secho("\n🛠️ provision: completo (idempotente). Valide: sysutils doxnet doctor", fg="cyan")


def register_ops(group):
    group.add_command(doctor)
    group.add_command(provision)
