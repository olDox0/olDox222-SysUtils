# -*- coding: utf-8 -*-
# test_doxcom_channel_fixes.py
"""Fase C (ProDeNov) — correções C1..C4 do canal ORN sobre doxcom."""
import asyncio
import tempfile
from pathlib import Path
from types import SimpleNamespace

import pytest

import _doxcom_testenv  # noqa: F401
from doxcom_sys.config import DEFAULT_DATA_PORT
from doxcom_sys.core.sha_handshake import verify_sha_match
from doxcom_sys.transfer import orn_client
from doxcom_sys.transfer.orn_client import OrnClient, OrnClientError
from doxcom_sys.transport.framing import FramingProtocol, MsgType
from doxcom_sys.transport.orn_server_handler import OrnServerHandler
from doxcom_sys.transport.server import NodeServer

REPO = _doxcom_testenv.REPO


def _run(coro):
    return asyncio.run(coro)


async def _with_server(fn, configure=None):
    srv = NodeServer(host="127.0.0.1", port=DEFAULT_DATA_PORT)
    if configure:
        configure(srv)
    await srv.start()
    try:
        return await fn()
    finally:
        await srv.stop()


class _FakePeers:
    def __init__(self, peer):
        self._peer = peer

    def find_peer(self, target):
        return self._peer


def _fake_beacon(peer):
    class FakeBeacon:
        def __init__(self, *a, **k):
            self.peers = _FakePeers(peer)

        async def start(self):
            pass

        async def stop(self):
            pass
    return FakeBeacon


# ── C1: o handshake resolve o alvo ──────────────────────────────────────────
def test_c1_target_is_ip_literal():
    async def go():
        c = OrnClient("127.0.0.1")
        await asyncio.wait_for(c.handshake(), 8)
        assert (c._server_ip, c._server_port) == ("127.0.0.1", DEFAULT_DATA_PORT)
    _run(_with_server(go))


def test_c1_pinned_host_ip_wins_over_codename():
    async def go():
        c = OrnClient("bluebaby", host_ip="127.0.0.1")
        await asyncio.wait_for(c.handshake(), 8)
        assert c._server_ip == "127.0.0.1"
    _run(_with_server(go))


def test_c1_discovery_success(monkeypatch):
    peer = SimpleNamespace(ip="127.0.0.1", tcp_port=DEFAULT_DATA_PORT)
    monkeypatch.setattr(orn_client, "DiscoveryBeacon", _fake_beacon(peer))

    async def go():
        c = OrnClient("bluebaby")
        await asyncio.wait_for(c.handshake(), 8)
        assert c._server_ip == "127.0.0.1"
    _run(_with_server(go))


def test_c1_discovery_failure_is_named(monkeypatch):
    monkeypatch.setattr(orn_client, "DiscoveryBeacon", _fake_beacon(None))

    async def go():
        c = OrnClient("bluebaby", discovery_timeout=0.5)
        with pytest.raises(OrnClientError) as ei:
            await c.handshake()
        assert ei.value.code == "DISCOVERY_FAILED"
    _run(go())


# ── C3: SHA indisponível / inválido nunca "casa" ────────────────────────────
@pytest.mark.parametrize("a,b", [("", ""), ("unknown", "unknown"), ("", "abc"), ("abc", "")])
def test_c3_verify_sha_rejects_empty_and_unknown(a, b):
    assert verify_sha_match(a, b) is False


def test_c3_verify_sha_still_matches_case_insensitive():
    assert verify_sha_match("ABCDEF" * 6 + "1234", ("abcdef" * 6 + "1234")) is True


def test_c3_server_without_git_answers_sha_unavailable():
    def no_git(srv):
        srv._orn_handler.repo_root = Path(tempfile.mkdtemp(prefix="nogit_"))

    async def go():
        c = OrnClient("127.0.0.1")
        with pytest.raises(OrnClientError) as ei:
            await asyncio.wait_for(c.handshake(), 8)
        assert ei.value.code == "SHA_UNAVAILABLE"
    _run(_with_server(go, configure=no_git))


def test_c3_client_without_git_is_named_error(monkeypatch):
    def boom(_root):
        raise FileNotFoundError("sem .git")
    monkeypatch.setattr(orn_client, "compute_repo_sha", boom)

    async def go():
        c = OrnClient("127.0.0.1")
        with pytest.raises(OrnClientError) as ei:
            await asyncio.wait_for(c.handshake(), 8)
        assert ei.value.code == "SHA_UNAVAILABLE"
    _run(_with_server(go))


# ── C4: pacotes regulares ───────────────────────────────────────────────────
@pytest.mark.parametrize("sub", ["transport", "utils", "core", "discovery", "transfer", "cli"])
def test_c4_packages_have_init(sub):
    assert (REPO / "doxcom_sys" / sub / "__init__.py").exists()
