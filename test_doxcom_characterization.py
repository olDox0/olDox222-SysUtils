# -*- coding: utf-8 -*-
# test_doxcom_characterization.py
"""T0 (ProDeNov) — testes de caracterização do canal doxcom.

Valem ANTES e DEPOIS do rename doxney -> doxcom. Isolados: usam DOXCOM_HOME,
portas e HOME temporários; não tocam no storage real do usuário.
Rodar:  python -m pytest test_doxcom_characterization.py -v
"""
import asyncio
import importlib
import os
import re
import sys
import tempfile
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent
_TMP = tempfile.mkdtemp(prefix="doxcom_t0_")
os.environ["DOXCOM_HOME"] = os.path.join(_TMP, "home")
os.environ["DOXCOM_DATA_PORT"] = "47991"
os.environ["DOXCOM_DISCOVERY_PORT"] = "47990"
os.environ["HOME"] = _TMP          # contrato orn_panel.json inexistente de propósito
os.environ["USERPROFILE"] = _TMP
sys.path.insert(0, str(REPO))

from doxcom_sys.config import DEFAULT_DATA_PORT                       # noqa: E402
from doxcom_sys.core.identity import NodeIdentity                      # noqa: E402
from doxcom_sys.core.sha_handshake import compute_repo_sha             # noqa: E402
from doxcom_sys.transfer.orn_client import OrnClient, OrnClientError   # noqa: E402
from doxcom_sys.transport.framing import FramingProtocol, MsgType      # noqa: E402
from doxcom_sys.transport.server import NodeServer                     # noqa: E402

EXPECTED_COMMANDS = {"name", "status", "firewall", "run", "peers", "msg", "send",
                     "doctor", "provision"}


def _run(coro):
    return asyncio.run(coro)


# ── Framing ─────────────────────────────────────────────────────────────────
def test_msgtypes_orn_values():
    assert (MsgType.ORN_HELLO, MsgType.ORN_HELLO_ACK, MsgType.ORN_INFER_REQ,
            MsgType.ORN_INFER_RESP, MsgType.ORN_INFER_ERR) == (10, 11, 12, 13, 14)


def test_framing_roundtrip_binary():
    async def go():
        data = b"\xde\xad\xbe\xef" * 512
        pkt = FramingProtocol.encode_frame(MsgType.FILE_CHUNK, {"offset": 0}, data)
        r = asyncio.StreamReader()
        r.feed_data(pkt)
        r.feed_eof()
        t, meta, binp = await FramingProtocol.decode_frame(r)
        assert t == MsgType.FILE_CHUNK and meta["offset"] == 0 and binp == data
    _run(go())


# ── Superfície do CLI que o main.py realmente carrega ───────────────────────
def _doxnet_target() -> str:
    src = (REPO / "cli" / "main.py").read_text(encoding="utf-8")
    m = re.search(r"'doxnet'\s*:\s*'([\w\.]+:\w+)'", src)
    assert m, "chave 'doxnet' ausente em cli/main.py"
    return m.group(1)


def test_cli_surface_from_main_lazy_map():
    mod_name, attr = _doxnet_target().split(":")
    cli = getattr(importlib.import_module(mod_name), attr)
    missing = EXPECTED_COMMANDS - set(cli.commands)
    assert not missing, f"comandos ausentes no CLI de '{mod_name}': {sorted(missing)}"


# ── Identidade / SHA ────────────────────────────────────────────────────────
def test_identity_stable_across_cwd():
    cwd0 = os.getcwd()
    try:
        os.chdir(tempfile.mkdtemp(prefix="cwdA_"))
        a = NodeIdentity.load_or_create(custom_name="t0node")
        os.chdir(tempfile.mkdtemp(prefix="cwdB_"))
        b = NodeIdentity.load_or_create()
    finally:
        os.chdir(cwd0)
    assert (a.node_id, a.codename) == (b.node_id, b.codename)


def test_repo_sha_is_git_commit():
    sha = compute_repo_sha(REPO)
    assert re.fullmatch(r"[0-9a-f]{40}", sha)


# ── Loopback do canal ORN (sem bridge) ──────────────────────────────────────
async def _with_server(fn):
    srv = NodeServer(host="127.0.0.1", port=DEFAULT_DATA_PORT)
    await srv.start()
    try:
        return await fn()
    finally:
        await srv.stop()


def test_loopback_handshake_sha_ok():
    async def go():
        c = OrnClient("self")
        c._server_ip, c._server_port = "127.0.0.1", DEFAULT_DATA_PORT
        ack = await asyncio.wait_for(c.handshake(), 8)
        assert ack["sha_ok"] is True
    _run(_with_server(go))


def test_loopback_infer_without_contract_is_named_error():
    async def go():
        c = OrnClient("self")
        c._server_ip, c._server_port = "127.0.0.1", DEFAULT_DATA_PORT
        with pytest.raises(OrnClientError) as ei:
            await asyncio.wait_for(c.infer("ping", max_tokens=8), 15)
        assert ei.value.code == "SERVER_OFFLINE"
    _run(_with_server(go))


# ── Bugs conhecidos (C1) — xfail strict: viram falha quando corrigidos ──────
@pytest.mark.xfail(strict=True, reason="C1: handshake não resolve o alvo (_server_ip fica None)")
def test_c1_handshake_resolves_target():
    async def go():
        ident = NodeIdentity.load_or_create()
        c = OrnClient(ident.codename)          # alvo = o próprio nó
        await asyncio.wait_for(c.handshake(), 8)
        assert c._server_ip == "127.0.0.1"
    _run(_with_server(go))


# ── Shim doxney_sys (R) ─────────────────────────────────────────────────────
def test_shim_doxney_is_same_module_object():
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        import doxney_sys.transport.framing as old
        import doxcom_sys.transport.framing as new
        import doxney_sys.cli.cmd_doxney as old_cli
        import doxcom_sys.cli.cmd_doxcom as new_cli
    assert old is new and old.MsgType is new.MsgType     # sem enum duplicado
    assert old_cli is new_cli


# ── doctor não pode acusar a si mesmo (R) ───────────────────────────────────
def test_doctor_hardcode_check_clean_on_repo():
    from doxcom_sys.cli import cmd_ops
    ok, msg = cmd_ops._check_hardcode()
    assert ok, msg
