#!/usr/bin/env python3
"""Self-test da F1: valida MsgTypes ORN_* + handshake SHA + cliente loopback."""
import asyncio
import sys
from pathlib import Path

# Adiciona o Sysutils_proj ao path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from doxcom_sys.transport.framing import MsgType, FramingProtocol
from doxcom_sys.core.sha_handshake import compute_repo_sha, verify_sha_match
from doxcom_sys.transfer.orn_client import OrnClient, OrnClientError


def test_msg_types():
    """Testa se os MsgTypes ORN_* estão registrados."""
    print("[1] MsgTypes ORN_*...")
    assert hasattr(MsgType, "ORN_HELLO"), "ORN_HELLO ausente"
    assert hasattr(MsgType, "ORN_HELLO_ACK"), "ORN_HELLO_ACK ausente"
    assert hasattr(MsgType, "ORN_INFER_REQ"), "ORN_INFER_REQ ausente"
    assert hasattr(MsgType, "ORN_INFER_RESP"), "ORN_INFER_RESP ausente"
    assert hasattr(MsgType, "ORN_INFER_ERR"), "ORN_INFER_ERR ausente"
    assert MsgType.ORN_HELLO == 10
    assert MsgType.ORN_HELLO_ACK == 11
    assert MsgType.ORN_INFER_REQ == 12
    assert MsgType.ORN_INFER_RESP == 13
    assert MsgType.ORN_INFER_ERR == 14
    print("    ✓ MsgTypes 10-14 registrados")


def test_sha_handshake():
    """Testa o cálculo do SHA do repo."""
    print("[2] SHA Handshake...")
    repo = Path.cwd()
    sha = compute_repo_sha(repo)
    assert len(sha) == 40, f"SHA inválido: {sha}"
    assert sha.isalnum(), f"SHA não-alphanumérico: {sha}"
    print(f"    ✓ SHA do HEAD: {sha[:16]}...")
    
    # Testa verificação
    assert verify_sha_match(sha, sha.upper()), "SHA match falhou (case-insensitive)"
    assert not verify_sha_match(sha, "0" * 40), "SHA match falso positivo"
    print("    ✓ verify_sha_match OK")


def test_orn_client_init():
    """Testa a inicialização do OrnClient."""
    print("[3] OrnClient init...")
    client = OrnClient("bluebaby", timeout=60.0)
    assert client.target == "bluebaby"
    assert client.timeout == 60.0
    assert client.identity.codename is not None
    print(f"    ✓ OrnClient criado (codename={client.identity.codename})")


async def test_framing_roundtrip():
    """Testa encoding/decoding de frame ORN_HELLO."""
    print("[4] Framing roundtrip (ORN_HELLO)...")
    meta = {
        "sha256": "a" * 40,
        "node_id": "test123",
        "codename": "grape",
        "ts": 1234567890.0,
        "model_wanted": "qwen2.5-coder-q2k"
    }
    frame = FramingProtocol.encode_frame(MsgType.ORN_HELLO, meta)
    assert frame[:4] == b"DOXN", "Magic bytes incorretos"
    
    # Simula reader
    reader = asyncio.StreamReader()
    reader.feed_data(frame)
    reader.feed_eof()
    
    msg_type, decoded_meta, binary = await FramingProtocol.decode_frame(reader)
    assert msg_type == MsgType.ORN_HELLO
    assert decoded_meta["sha256"] == meta["sha256"]
    assert decoded_meta["codename"] == "grape"
    assert binary == b""
    print("    ✓ Frame ORN_HELLO encode/decode OK")


async def main():
    print("=" * 64)
    print("SELF-TEST F1 — ORN_RELAY PROTOCOL")
    print("=" * 64)
    
    try:
        test_msg_types()
        test_sha_handshake()
        test_orn_client_init()
        await test_framing_roundtrip()
        
        print("\n" + "=" * 64)
        print("✅ F1 VALIDADA — todos os testes passaram")
        print("=" * 64)
        return 0
    except Exception as e:
        print(f"\n❌ FALHA: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))