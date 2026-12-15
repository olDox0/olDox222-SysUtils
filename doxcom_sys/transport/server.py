# doxney_sys/transport/server.py
"""
Servidor TCP de Comunicação e Recepção STRAP de Arquivos.
Garante controle de cota (<=100MB), gravação em chunks e integridade SHA-256.
"""
import asyncio
import hashlib
from pathlib import Path
from doxcom_sys.config import DEFAULT_DATA_PORT, MAX_FILE_SIZE_BYTES, RECEIVED_DIR, TEMP_DIR, ensure_storage
from doxcom_sys.transport.framing import FramingProtocol, MsgType
from doxcom_sys.transport.orn_server_handler import OrnServerHandler

class NodeServer:
    def __init__(self, host: str = "0.0.0.0", port: int = DEFAULT_DATA_PORT):
        self.host = host
        self.port = port
        self.server = None
        self._transfers = {}  # file_id: {path, hasher, expected_size, expected_hash, received}
        self._orn_handler = OrnServerHandler()  # Handler ORN_* (F1)
        ensure_storage()

    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        addr = writer.get_extra_info("peername")
        try:
            while not reader.at_eof():
                msg_type, meta, payload = await FramingProtocol.decode_frame(reader)
                
                # ── 1. PING / HEARTBEAT ──
                if msg_type == MsgType.PING:
                    writer.write(FramingProtocol.encode_frame(MsgType.PONG, {"ack": True}))
                    await writer.drain()

                # ── 2. MENSAGEM DE CHAT ──
                elif msg_type == MsgType.TEXT_MSG:
                    sender = meta.get("from", addr[0])
                    print(f"\n💬 [{sender}] {meta.get('text')}")

                # ── 3. OFERTA DE ARQUIVO (QUOTA CHECK) ──
                elif msg_type == MsgType.FILE_OFFER:
                    file_id = meta["file_id"]
                    filename = Path(meta["name"]).name  # Sanitização contra Path Traversal
                    size = meta["size"]
                    sha256 = meta["sha256"]

                    if size > MAX_FILE_SIZE_BYTES:
                        resp = FramingProtocol.encode_frame(
                            MsgType.ERROR,
                            {"error": f"Arquivo excede o teto estrito de 100MB ({size} bytes)"}
                        )
                        writer.write(resp)
                        await writer.drain()
                        continue

                    part_file = TEMP_DIR / f"{file_id}.doxpart"
                    self._transfers[file_id] = {
                        "final_name": filename,
                        "path": part_file,
                        "hasher": hashlib.sha256(),
                        "expected_size": size,
                        "expected_hash": sha256,
                        "received": 0,
                        "file_obj": open(part_file, "wb")
                    }

                    writer.write(FramingProtocol.encode_frame(MsgType.FILE_ACK, {"file_id": file_id, "ready": True}))
                    await writer.drain()
                    print(f"\n📥 [RECEBENDO] {filename} ({size / (1024*1024):.2f} MB)...")

                # ── 4. CHUNKS DO ARQUIVO ──
                elif msg_type == MsgType.FILE_CHUNK:
                    file_id = meta["file_id"]
                    t = self._transfers.get(file_id)
                    if t:
                        t["file_obj"].write(payload)
                        t["hasher"].update(payload)
                        t["received"] += len(payload)

                # ── 5. FINALIZAÇÃO E VALIDAÇÃO DE INTEGRIDADE ──
                elif msg_type == MsgType.FILE_END:
                    file_id = meta["file_id"]
                    t = self._transfers.pop(file_id, None)
                    if t:
                        t["file_obj"].close()
                        calc_hash = t["hasher"].hexdigest()
                        
                        if calc_hash.lower() == t["expected_hash"].lower():
                            dest = RECEIVED_DIR / t["final_name"]
                            # Evita sobrescrita silenciosa no Windows
                            if dest.exists():
                                dest = RECEIVED_DIR / f"{dest.stem}_{file_id[:4]}{dest.suffix}"
                            t["path"].rename(dest)
                            print(f"\n✔ [CONCLUÍDO] Arquivo salvo em: {dest.name}")
                            writer.write(FramingProtocol.encode_frame(MsgType.FILE_ACK, {"file_id": file_id, "success": True}))
                        else:
                            t["path"].unlink(missing_ok=True)
                            print(f"\n✖ [CORROMPIDO] Falha de SHA-256 no arquivo {t['final_name']}!")
                            writer.write(FramingProtocol.encode_frame(MsgType.ERROR, {"error": "Falha na verificação de integridade"}))
                        await writer.drain()

                # ── 6. ORN_RELAY HANDSHAKE (F1) ──────────────────────────
                elif msg_type == MsgType.ORN_HELLO:
                    await self._orn_handler.handle_orn_hello(meta, writer)

                # ── 7. ORN_RELAY INFERÊNCIA (F2) ─────────────────────────
                elif msg_type == MsgType.ORN_INFER_REQ:
                    await self._orn_handler.handle_orn_infer_req(meta, writer)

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
