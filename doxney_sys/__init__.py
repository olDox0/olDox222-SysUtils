# -*- coding: utf-8 -*-
# doxney_sys/__init__.py
"""SHIM DE COMPATIBILIDADE (deprecado): `doxney_sys` foi renomeado para `doxcom_sys`.

Todo `import doxney_sys.X` resolve para o MESMO objeto de módulo `doxcom_sys.X`
(sem cópia, sem enum duplicado). `cmd_doxney` -> `cmd_doxcom`.
Remoção prevista após 1 ciclo de uso. Rollback do rename: commit base a0fbbed (branch rename/doxcom parte dele).
"""
import importlib
import importlib.abc
import importlib.util
import sys
import warnings

warnings.warn("doxney_sys está deprecado; use doxcom_sys", DeprecationWarning, stacklevel=2)

_RENAMED = {"cli.cmd_doxney": "cli.cmd_doxcom"}


class _AliasLoader(importlib.abc.Loader):
    def __init__(self, target: str):
        self.target = target

    def create_module(self, spec):
        return importlib.import_module(self.target)

    def exec_module(self, module):  # já executado como doxcom_sys.*
        pass


class _AliasFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if not fullname.startswith("doxney_sys."):
            return None
        sub = fullname[len("doxney_sys."):]
        real = "doxcom_sys." + _RENAMED.get(sub, sub)
        try:
            importlib.import_module(real)
        except ImportError:
            return None
        return importlib.util.spec_from_loader(fullname, _AliasLoader(real))


if not any(isinstance(f, _AliasFinder) for f in sys.meta_path):
    sys.meta_path.insert(0, _AliasFinder())
