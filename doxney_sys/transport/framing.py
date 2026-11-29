# doxney_sys/transport/framing.py
"""
Protocolo de Framing Binário sobre TCP para Python 3.12.
Evita problemas de fragmentação de pacotes e multiplexa controle de dados.
"""
import asyncio
import json
import struct
from enum import IntEnum
from doxney_sys.config import MAGIC_BYTES

class MsgType(IntEnum):
    PING = 1
    PONG = 2
    TEXT_MSG = 3
    FILE_OFFER = 4
    FILE_ACK = 5
    ERROR = 99

HEADER_STRUCT = "!4sHI"  # 4B magic, 2B msg_type, 4B payload_len (Total: 10 bytes)
HEADER_SIZE = struct.calcsize(HEADER_STRUCT)

class FramingProtocol:
    @staticmethod
    def pack(msg_type: MsgType, payload: dict) -> bytes:
        """Serializa a mensagem em frame binário estruturado."""
        body = json.dumps(payload).encode("utf-8")
        header = struct.pack(HEADER_STRUCT, MAGIC_BYTES, int(msg_type), len(body))
        return header + body

    @staticmethod
    async def read_frame(reader: asyncio.StreamReader) -> tuple[MsgType, dict]:
        """Lê exatamente um frame TCP completo de forma não-bloqueante."""
        header_data = await reader.readexactly(HEADER_SIZE)
        magic, type_int, length = struct.unpack(HEADER_STRUCT, header_data)

        if magic != MAGIC_BYTES:
            raise ValueError(f"[ERR_MAGIC_MISMATCH] Header inválido recebido: {magic}")

        payload_data = await reader.readexactly(length)
        payload = json.loads(payload_data.decode("utf-8"))
        return MsgType(type_int), payload

if __name__ == "__main__":
    async def _test():
        print("[TESTE] Testando empacotamento e desempacotamento de Frame...")
        packet = FramingProtocol.pack(MsgType.PING, {"status": "alive", "node": "WinMaster"})
        assert packet.startswith(MAGIC_BYTES)
        
        # Simula StreamReader
        reader = asyncio.StreamReader()
        reader.feed_data(packet)
        reader.feed_eof()
        
        m_type, body = await FramingProtocol.read_frame(reader)
        assert m_type == MsgType.PING
        assert body["node"] == "WinMaster"
        print(f"[OK] Framing funcionando perfeitamente: Tipo={m_type.name} | Body={body}")

    asyncio.run(_test())
