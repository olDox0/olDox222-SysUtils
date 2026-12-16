# -*- coding: utf-8 -*-
# test_doxcom_orn_ask.py
"""D1 — `sysutils doxnet orn-ask`: contrato com o painel Doxly (arquivos req/resp + exit codes).

Contrato de resposta (arquivo --resp): texto puro em sucesso; em erro,
`ERROR: <CODE>: <mensagem>`. O arquivo só aparece COMPLETO (escrita atômica),
pois o painel faz polling e considera "não vazio" como resposta pronta.
"""
import asyncio
import json
import sys
import threading

import pytest
from click.testing import CliRunner

import _doxcom_testenv
from doxcom_sys.cli.cmd_doxcom import cli
from doxcom_sys.cli.cmd_orn import EXIT_CODES, exit_code_for
from doxcom_sys.config import DEFAULT_DATA_PORT
from doxcom_sys.transport.server import NodeServer
from doxcom_sys.utils import paths
from test_doxcom_orn_comm import FAKE_BRIDGE


class _BgServer:
    """NodeServer em thread própria (o CLI usa asyncio.run no thread principal)."""
    def __enter__(self):
        self.loop = asyncio.new_event_loop()
        self.ready = threading.Event()
        self.srv = None

        def run():
            asyncio.set_event_loop(self.loop)
            self.srv = NodeServer(host="127.0.0.1", port=DEFAULT_DATA_PORT)
            self.loop.run_until_complete(self.srv.start())
            self.ready.set()
            self.loop.run_forever()
        self.t = threading.Thread(target=run, daemon=True)
        self.t.start()
        assert self.ready.wait(5)
        return self

    def __exit__(self, *a):
        asyncio.run_coroutine_threadsafe(self.srv.stop(), self.loop).result(5)
        self.loop.call_soon_threadsafe(self.loop.stop)
        self.t.join(5)
        self.loop.close()


@pytest.fixture
def bridge_env():
    work = _doxcom_testenv.TMP / "bridge_work_ask"
    work.mkdir(exist_ok=True)
    bridge = work / "fake_bridge.py"
    bridge.write_text(FAKE_BRIDGE, encoding="utf-8")
    cp = paths.contract_path()
    cp.parent.mkdir(parents=True, exist_ok=True)
    cp.write_text(json.dumps({"python": sys.executable, "bridge": str(bridge),
                              "workdir": str(work), "direct": True}), encoding="utf-8")
    yield work
    cp.unlink(missing_ok=True)


def _ask(tmp_path, prompt, *extra):
    req, resp = tmp_path / "req.txt", tmp_path / "resp.txt"
    req.write_text(prompt, encoding="utf-8")
    res = CliRunner().invoke(cli, ["orn-ask", "127.0.0.1", "--req", str(req), "--resp", str(resp),
                                   "--tokens", "16", *extra])
    text = resp.read_text(encoding="utf-8") if resp.exists() else None
    return res.exit_code, text


def test_success_writes_text_and_exit_0(bridge_env, tmp_path):
    with _BgServer():
        code, text = _ask(tmp_path, "olá ✓")
    assert code == 0 and text == "ECHO:olá ✓"


def test_resp_has_no_leftover_tmp_files(bridge_env, tmp_path):
    with _BgServer():
        _ask(tmp_path, "x")
    assert sorted(p.name for p in tmp_path.iterdir()) == ["req.txt", "resp.txt"]


def test_bridge_error_is_error_line_and_exit_6(bridge_env, tmp_path):
    with _BgServer():
        code, text = _ask(tmp_path, "error x")
    assert code == EXIT_CODES["SERVER_ERROR"] == 6
    assert text.startswith("ERROR: SERVER_ERROR: ") and "modelo ausente" in text


def test_crash_maps_to_exit_6(bridge_env, tmp_path):
    with _BgServer():
        code, text = _ask(tmp_path, "crash x")
    assert code == 6 and text.startswith("ERROR: INFER_CRASH: ")


def test_peer_gone_exit_3(tmp_path):
    code, text = _ask(tmp_path, "ninguém ouvindo")
    assert code == 3 and text.startswith("ERROR: PEER_GONE: ")


def test_quota_exit_5(bridge_env, tmp_path):
    with _BgServer():
        code, text = _ask(tmp_path, "a" * (300 * 1024))
    assert code == 5 and text.startswith("ERROR: QUOTA: ")


def test_timeout_exit_4(bridge_env, tmp_path):
    with _BgServer():
        code, text = _ask(tmp_path, "sleep x", "--timeout", "1.5")
    assert code == 4 and text.startswith("ERROR: TIMEOUT: ")


def test_missing_req_file_is_named_and_written(tmp_path):
    resp = tmp_path / "resp.txt"
    res = CliRunner().invoke(cli, ["orn-ask", "127.0.0.1", "--req", str(tmp_path / "nao_existe.txt"),
                                   "--resp", str(resp)])
    assert res.exit_code == 1
    assert resp.read_text(encoding="utf-8").startswith("ERROR: REQ_UNREADABLE: ")


def test_stale_resp_is_removed_before_asking(bridge_env, tmp_path):
    (tmp_path / "resp.txt").write_text("VELHO", encoding="utf-8")
    code, text = _ask(tmp_path, "sem servidor")      # falha rápido: PEER_GONE
    assert text.startswith("ERROR: PEER_GONE")        # nunca devolve o "VELHO"


def test_exit_code_table_is_complete():
    for code in ("SHA_DRIFT", "SHA_UNAVAILABLE", "PEER_GONE", "DISCOVERY_FAILED", "TIMEOUT",
                 "QUOTA", "SERVER_OFFLINE", "SERVER_ERROR", "INFER_CRASH", "PROTOCOL"):
        assert exit_code_for(code) != 0
    assert exit_code_for("QUALQUER_COISA") == 1


def test_orn_ask_registered_in_cli():
    assert "orn-ask" in cli.commands


def test_provision_creates_panel_ipc_dir():
    """O painel Doxly grava o req em ~/.doxoade/orn_panel; sem a pasta daria IPC_FAIL."""
    d = paths.panel_ipc_dir()
    if d.exists():
        d.rmdir()
    res = CliRunner().invoke(cli, ["provision"])
    assert res.exit_code == 0, res.output
    assert d.is_dir()
