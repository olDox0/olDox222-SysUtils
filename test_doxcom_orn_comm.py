# -*- coding: utf-8 -*-
# test_doxcom_orn_comm.py
"""N1 (ProDeNov) — comunicação ORN sobre doxcom com BRIDGE FALSO (sem modelo).

Cliente OrnClient -> TCP doxcom -> NodeServer -> OrnServerHandler -> subprocess
(bridge falso) -> resposta. Cobre integridade, erros nomeados e limpeza de IPC.
Roda em Linux e Windows. Rodar:  python -m pytest test_doxcom_orn_comm.py -v
"""
import asyncio
import hashlib
import json
import sys
import textwrap

import pytest

import _doxcom_testenv
from doxcom_sys.config import DEFAULT_DATA_PORT
from doxcom_sys.transfer.orn_client import OrnClient, OrnClientError
from doxcom_sys.transport.server import NodeServer
from doxcom_sys.utils import paths

FAKE_BRIDGE = textwrap.dedent('''
    import argparse, json, os, sys, time
    ap = argparse.ArgumentParser()
    ap.add_argument("--req"); ap.add_argument("--resp"); ap.add_argument("--tokens")
    ap.add_argument("--direct", action="store_true")
    a = ap.parse_args()
    prompt = open(a.req, encoding="utf-8").read()
    json.dump({"argv": sys.argv[1:], "cwd": os.getcwd()}, open("argv.json", "w"))
    if prompt.startswith("sleep"):
        time.sleep(30)
    elif prompt.startswith("crash"):
        sys.exit(3)
    elif prompt.startswith("error"):
        open(a.resp, "w", encoding="utf-8").write("ERROR: modelo ausente")
    else:
        open(a.resp, "w", encoding="utf-8").write("ECHO:" + prompt)
''')


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _run(coro):
    return asyncio.run(coro)


async def _with_server(fn):
    srv = NodeServer(host="127.0.0.1", port=DEFAULT_DATA_PORT)
    await srv.start()
    try:
        return await fn()
    finally:
        await srv.stop()


@pytest.fixture
def bridge_env():
    """Contrato orn_panel.json temporário apontando para o bridge falso."""
    work = _doxcom_testenv.TMP / "bridge_work"
    work.mkdir(exist_ok=True)
    bridge = work / "fake_bridge.py"
    bridge.write_text(FAKE_BRIDGE, encoding="utf-8")
    cp = paths.contract_path()
    cp.parent.mkdir(parents=True, exist_ok=True)
    cp.write_text(json.dumps({"python": sys.executable, "bridge": str(bridge),
                              "workdir": str(work), "direct": True}), encoding="utf-8")
    yield work
    cp.unlink(missing_ok=True)


def _infer(prompt, max_tokens=64, **client_kw):
    async def go():
        c = OrnClient("127.0.0.1", **client_kw)
        return await c.infer(prompt, max_tokens=max_tokens)
    return _run(_with_server(go))


def _ipc_leftovers():
    d = paths.relay_ipc_dir()
    return [p.name for p in d.glob("*")] if d.exists() else []


# ── Caminho feliz / integridade ─────────────────────────────────────────────
def test_echo_roundtrip_integrity(bridge_env):
    prompt = "def soma(a, b):\n    return a + b  # ação ✓ 日本語"
    r = _infer(prompt)
    assert r["success"] and r["text"] == "ECHO:" + prompt
    assert _sha(r["text"]) == _sha("ECHO:" + prompt)


def test_bridge_receives_direct_tokens_and_workdir(bridge_env):
    _infer("hello", max_tokens=64)
    info = json.loads((bridge_env / "argv.json").read_text(encoding="utf-8"))
    assert "--direct" in info["argv"]
    assert info["argv"][info["argv"].index("--tokens") + 1] == "64"
    assert str(bridge_env.resolve()) == str(__import__("pathlib").Path(info["cwd"]).resolve())


def test_ipc_files_cleaned_after_request(bridge_env):
    _infer("limpeza")
    assert _ipc_leftovers() == []


def test_ipc_dir_is_the_single_source_of_truth(bridge_env):
    """C2: o IPC vive em paths.relay_ipc_dir(), não em ~/.doxoade/orn_relay."""
    _infer("onde?")
    legacy = paths.contract_path().parent / "orn_relay"
    assert paths.relay_ipc_dir().exists()
    assert not legacy.exists()


def test_concurrent_requests_do_not_cross(bridge_env):
    async def go():
        prompts = [f"req-{i}-" + "x" * (50 * i) for i in range(5)]

        async def one(p):
            return await OrnClient("127.0.0.1").infer(p, max_tokens=8)
        res = await asyncio.gather(*(one(p) for p in prompts))
        for p, r in zip(prompts, res):
            assert r["text"] == "ECHO:" + p
    _run(_with_server(go))
    assert _ipc_leftovers() == []


def test_large_prompt_under_quota_ok(bridge_env):
    prompt = "a" * (200 * 1024)
    r = _infer(prompt)
    assert len(r["text"]) == len("ECHO:") + len(prompt)


# ── Erros nomeados (matriz Typhon do blitzplan) ─────────────────────────────
def test_quota_prompt_over_256kb(bridge_env):
    with pytest.raises(OrnClientError) as ei:
        _infer("a" * (300 * 1024))
    assert ei.value.code == "QUOTA"
    assert _ipc_leftovers() == []


def test_bridge_error_text_is_server_error(bridge_env):
    with pytest.raises(OrnClientError) as ei:
        _infer("error por favor")
    assert ei.value.code == "SERVER_ERROR" and "modelo ausente" in ei.value.message


def test_bridge_crash_without_response(bridge_env):
    with pytest.raises(OrnClientError) as ei:
        _infer("crash agora")
    assert ei.value.code == "INFER_CRASH" and "rc=3" in ei.value.message
    assert _ipc_leftovers() == []


def test_bridge_hang_is_named_timeout_not_client_timeout(bridge_env):
    """O erro TIMEOUT do servidor deve chegar ANTES do timeout do cliente."""
    with pytest.raises(OrnClientError) as ei:
        _infer("sleep forever", timeout=1.5)
    assert ei.value.code == "TIMEOUT"
    assert _ipc_leftovers() == []


def test_contract_missing_is_server_offline():
    cp = paths.contract_path()
    cp.unlink(missing_ok=True)
    with pytest.raises(OrnClientError) as ei:
        _infer("sem contrato")
    assert ei.value.code == "SERVER_OFFLINE"


def test_contract_with_dead_paths_is_server_offline():
    cp = paths.contract_path()
    cp.parent.mkdir(parents=True, exist_ok=True)
    cp.write_text(json.dumps({"python": "/nao/existe/python", "bridge": "/nao/existe/b.py",
                              "workdir": "/nao/existe"}), encoding="utf-8")
    try:
        with pytest.raises(OrnClientError) as ei:
            _infer("contrato morto")
        assert ei.value.code == "SERVER_OFFLINE"
    finally:
        cp.unlink(missing_ok=True)


# ── F4: falhas de rede nomeadas ─────────────────────────────────────────────
def test_peer_gone_when_nothing_listens():
    async def go():
        with pytest.raises(OrnClientError) as ei:
            await OrnClient("127.0.0.1").handshake()
        assert ei.value.code == "PEER_GONE"
    _run(go())


def test_connect_timeout_is_named_with_firewall_hint(monkeypatch):
    from doxcom_sys.transfer import orn_client

    async def never(*a, **k):
        await asyncio.sleep(30)
    monkeypatch.setattr(orn_client.asyncio, "open_connection", never)

    async def go():
        with pytest.raises(OrnClientError) as ei:
            await OrnClient("127.0.0.1", connect_timeout=0.3).handshake()
        assert ei.value.code == "TIMEOUT" and "firewall" in ei.value.message.lower()
    _run(go())
