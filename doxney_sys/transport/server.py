# doxney_sys/transport/server.py
"""
Servidor TCP de Comunicação e Controle para nós Doxney.
Escuta conexões e gerencia requisições assíncronas no Windows (IOCP).
"""
import asyncio
from doxney_sys.config import DEFAULT_DATA_PORT
from doxney_sys.transport.framing import FramingProtocol, MsgType

class NodeServer:
    def __init__(self, host: str = "0.0.0.0", port: int = DEFAULT_DATA_PORT):
        self.host = host
        self.port = port
        self.server = None

    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        """Trata requisições recebidas via TCP."""
        addr = writer.get_extra_info("peername")
        try:
            while not reader.at_eof():
                msg_type, payload = await FramingProtocol.read_frame(reader)
                
                if msg_type == MsgType.PING:
                    response = FramingProtocol.pack(MsgType.PONG, {"ack": True})
                    writer.write(response)
                    await writer.drain()
                elif msg_type == MsgType.TEXT_MSG:
                    print(f"\n💬 [{addr[0]}] Mensagem: {payload.get('text')}")
        except (asyncio.IncompleteReadError, ConnectionResetError):
            pass
        finally:
            writer.close()
            await writer.wait_closed()

    async def start(self):
        self.server = await asyncio.start_server(self.handle_client, self.host, self.port)

    async def stop(self):
        if self.server:
            self.server.close()
            await self.server.wait_closed()

if __name__ == "__main__":
    print("[TESTE] NodeServer compilado e estruturado.")
