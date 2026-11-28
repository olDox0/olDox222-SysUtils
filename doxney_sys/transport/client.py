# doxney_sys/transport/client.py
"""
Cliente TCP Assíncrono para o Subsistema Doxney.
Executa conexões P2P diretas, envio de mensagens e streaming de arquivos STRAP.
"""
import asyncio
import uuid
from pathlib import Path
from doxney_sys.config import DEFAULT_DATA_PORT, CHUNK_SIZE_BYTES
from doxney_sys.transfer.strap_engine import StrapEngine
from doxney_sys.transport.framing import FramingProtocol, MsgType

class NodeClient:
    def __init__(self, target_ip: str, port: int = DEFAULT_DATA_PORT):
        self.target_ip = target_ip
        self.port = port

    async def send_message(self, text: str, sender_name: str) -> bool:
        """Envia mensagem de texto imediata para o peer."""
        reader, writer = await asyncio.open_connection(self.target_ip, self.port)
        try:
            packet = FramingProtocol.encode_frame(
                MsgType.TEXT_MSG,
                {"from": sender_name, "text": text}
            )
            writer.write(packet)
            await writer.drain()
            return True
        finally:
            writer.close()
            await writer.wait_closed()

    async def send_file(self, file_path: Path, progress_callback=None) -> bool:
        """Transmite arquivo em chunks via STRAP com validação de cota."""
        meta = StrapEngine.inspect_file(file_path)
        file_id = str(uuid.uuid4())[:8]
        reader, writer = await asyncio.open_connection(self.target_ip, self.port)

        try:
            # 1. Enviar Oferta (Handshake)
            offer = FramingProtocol.encode_frame(MsgType.FILE_OFFER, {
                "file_id": file_id,
                "name": meta["name"],
                "size": meta["size"],
                "sha256": meta["sha256"]
            })
            writer.write(offer)
            await writer.drain()

            # 2. Aguarda Aceite
            m_type, resp_meta, _ = await FramingProtocol.decode_frame(reader)
            if m_type == MsgType.ERROR or not resp_meta.get("ready"):
                raise RuntimeError(resp_meta.get("error", "Rejeitado pelo receptor"))

            # 3. Streaming de Chunks
            sent_bytes = 0
            with open(file_path, "rb") as f:
                while chunk := f.read(CHUNK_SIZE_BYTES):
                    frame = FramingProtocol.encode_frame(
                        MsgType.FILE_CHUNK,
                        {"file_id": file_id, "offset": sent_bytes},
                        chunk
                    )
                    writer.write(frame)
                    await writer.drain()
                    sent_bytes += len(chunk)
                    if progress_callback:
                        progress_callback(sent_bytes, meta["size"])

            # 4. Finalização
            end_frame = FramingProtocol.encode_frame(MsgType.FILE_END, {"file_id": file_id})
            writer.write(end_frame)
            await writer.drain()

            # Confirmação final
            final_type, final_meta, _ = await FramingProtocol.decode_frame(reader)
            return final_type == MsgType.FILE_ACK and final_meta.get("success", False)

        finally:
            writer.close()
            await writer.wait_closed()

if __name__ == "__main__":
    print("[TESTE] NodeClient compilado com sucesso.")
