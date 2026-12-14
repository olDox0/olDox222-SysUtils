# doxcom_sys/transport/framing.py
"""Protocolo de Framing Binário — estendido com MsgTypes ORN_* (10-14)."""
import asyncio
import json
import struct
from enum import IntEnum
from doxcom_sys.config import MAGIC_BYTES

class MsgType(IntEnum):
    # ── Originais (1-7, 99) ──────────────────────────────────────────────
    PING = 1
    PONG = 2
    TEXT_MSG = 3
    FILE_OFFER = 4
    FILE_ACK = 5
    FILE_CHUNK = 6
    FILE_END = 7
    ERROR = 99
    
    # ── ORN_RELAY (10-14) ────────────────────────────────────────────────
    ORN_HELLO = 10          # Handshake inicial (cliente → host)
    ORN_HELLO_ACK = 11      # Confirmação do host (host → cliente)
    ORN_INFER_REQ = 12      # Requisição de inferência (cliente → host)
    ORN_INFER_RESP = 13     # Resposta de inferência (host → cliente)
    ORN_INFER_ERR = 14      # Erro de inferência (host → cliente)

HEADER_STRUCT = "!4sHII"
HEADER_SIZE = struct.calcsize(HEADER_STRUCT)

class FramingProtocol:
    @staticmethod
    def encode_frame(msg_type: MsgType, meta: dict, binary_payload: bytes = b"") -> bytes:
        meta_bytes = json.dumps(meta).encode("utf-8")
        header = struct.pack(
            HEADER_STRUCT,
            MAGIC_BYTES,
            int(msg_type),
            len(meta_bytes),
            len(binary_payload)
        )
        return header + meta_bytes + binary_payload

    @staticmethod
    async def decode_frame(reader: asyncio.StreamReader) -> tuple[MsgType, dict, bytes]:
        header_data = await reader.readexactly(HEADER_SIZE)
        magic, type_int, meta_len, bin_len = struct.unpack(HEADER_STRUCT, header_data)
        if magic != MAGIC_BYTES:
            raise ValueError(f"[ERR_MAGIC_MISMATCH] Header inválido: {magic}")
        meta_bytes = await reader.readexactly(meta_len)
        meta = json.loads(meta_bytes.decode("utf-8"))
        binary_payload = b""
        if bin_len > 0:
            binary_payload = await reader.readexactly(bin_len)
        return MsgType(type_int), meta, binary_payload

    pack = encode_frame
    read_frame = decode_frame

if __name__ == "__main__":
    async def _test():
        print("[TESTE] Validando Framing Binário...")
        data = b"\xde\xad\xbe\xef" * 512
        packet = FramingProtocol.encode_frame(MsgType.FILE_CHUNK, {"offset": 0}, data)
        assert packet.startswith(MAGIC_BYTES)
        
        reader = asyncio.StreamReader()
        reader.feed_data(packet)
        reader.feed_eof()
        
        m_type, meta, bin_out = await FramingProtocol.decode_frame(reader)
        assert m_type == MsgType.FILE_CHUNK
        assert bin_out == data
        print("[OK] Framing binário e aliases validados!")

    asyncio.run(_test())
