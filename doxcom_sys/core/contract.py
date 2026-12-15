# doxcom_sys/core/contract.py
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
