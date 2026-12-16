# doxcom_sys/utils/paths.py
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


def panel_ipc_dir() -> Path:
    """Pasta onde o painel Doxly (Lua) grava req/resp do modo relay."""
    return Path.home() / ".doxoade" / "orn_panel"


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
