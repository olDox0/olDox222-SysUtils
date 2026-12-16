# -*- coding: utf-8 -*-
# test_doxcom_firewall.py
"""R-fw — migração de regras DoxneyNet_* -> DoxcomNet_* (sem tocar no firewall real)."""
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from doxcom_sys.utils import firewall as fw  # noqa: E402
from doxcom_sys.utils.firewall import FirewallManager, build_migration_plan, rollback_plan  # noqa: E402


def _fake_rules(monkeypatch, existing: set):
    monkeypatch.setattr(fw, "IS_WINDOWS", True)
    monkeypatch.setattr(FirewallManager, "_exists", staticmethod(lambda name: name in existing))


def test_plan_adds_before_deleting():
    plan = build_migration_plan(legacy_present=True, new_present=False)
    kinds = [("add" if " add rule " in c else "delete") for c in plan]
    assert kinds == ["add", "add", "delete", "delete"]
    assert all("DoxcomNet" in c for c in plan if " add rule " in c)
    assert all("DoxneyNet" in c for c in plan if " delete rule " in c)


def test_plan_empty_when_nothing_to_do():
    assert build_migration_plan(False, True) == []


def test_rollback_restores_legacy_names():
    rb = rollback_plan()
    assert any("add rule" in c and "DoxneyNet_TCP_IN" in c for c in rb)
    assert any("delete rule" in c and "DoxcomNet_TCP_IN" in c for c in rb)


def test_check_rules_accepts_legacy_only(monkeypatch):
    _fake_rules(monkeypatch, {"DoxneyNet_TCP_IN"})
    assert FirewallManager.check_rules() is True


def test_check_rules_false_when_none(monkeypatch):
    _fake_rules(monkeypatch, set())
    assert FirewallManager.check_rules() is False


def test_migrate_dry_run_executes_nothing(monkeypatch):
    _fake_rules(monkeypatch, {"DoxneyNet_TCP_IN", "DoxneyNet_UDP_IN"})

    def boom(*a, **k):
        raise AssertionError("dry-run não pode executar comandos")
    monkeypatch.setattr(subprocess, "run", boom)
    ok, msg, plan = FirewallManager.migrate_legacy(dry_run=True)
    assert ok and msg.startswith("DRY-RUN") and len(plan) == 4


def test_migrate_apply_requires_admin(monkeypatch):
    _fake_rules(monkeypatch, {"DoxneyNet_TCP_IN"})
    monkeypatch.setattr(fw, "is_admin", lambda: False)
    ok, msg, plan = FirewallManager.migrate_legacy(dry_run=False)
    assert not ok and "Administrador" in msg


def test_migrate_non_windows_is_noop(monkeypatch):
    monkeypatch.setattr(fw, "IS_WINDOWS", False)
    ok, _, plan = FirewallManager.migrate_legacy(dry_run=False)
    assert ok and plan == []
