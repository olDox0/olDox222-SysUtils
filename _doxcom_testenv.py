# -*- coding: utf-8 -*-
# _doxcom_testenv.py
"""Ambiente isolado e idempotente para os testes doxcom (importar ANTES de doxcom_sys).

Redireciona DOXCOM_HOME, HOME e portas para um diretório temporário, de modo que
nenhum teste toque no storage/contrato reais do usuário. Escopo: só quem importa.
"""
import os
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent

if "DOXCOM_TESTENV_DIR" not in os.environ:
    _tmp = tempfile.mkdtemp(prefix="doxcom_tests_")
    os.environ["DOXCOM_TESTENV_DIR"] = _tmp
    os.environ["DOXCOM_HOME"] = os.path.join(_tmp, "home")
    os.environ["DOXCOM_DATA_PORT"] = "47991"
    os.environ["DOXCOM_DISCOVERY_PORT"] = "47990"
    os.environ["HOME"] = _tmp          # contrato orn_panel.json inexistente por padrão
    os.environ["USERPROFILE"] = _tmp

TMP = Path(os.environ["DOXCOM_TESTENV_DIR"])

if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))
