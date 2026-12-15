# Sysutils_proj/Sysutils_proj/doxcom_sys/transport/patch_orn_server_handlers.py
# -*- coding: utf-8 -*-
"""Registra handlers ORN_* no NodeServer (F1: protocolo)."""
import re, shutil, subprocess, sys, time
from pathlib import Path

SERVER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\server.py")
src = SERVER.read_text(encoding="utf-8")

# ── [1] Import do OrnServerHandler ────────────────────────────────────────
if "OrnServerHandler" not in src:
    old = "from doxcom_sys.transport.framing import FramingProtocol, MsgType"
    new = (old + "\nfrom doxcom_sys.transport.orn_server_handler import OrnServerHandler")
    assert src.count(old) == 1, f"âncora import: {src.count(old)}"
    src = src.replace(old, new, 1)
    print("[1] import OrnServerHandler adicionado")
else:
    print("[1] import já presente")

# ── [2] Instanciar handler no __init__ ────────────────────────────────────
if "self._orn_handler" not in src:
    old = "self._transfers = {}  # file_id: {path, hasher, expected_size, expected_hash, received}"
    new = old + "\n        self._orn_handler = OrnServerHandler()  # Handler ORN_* (F1)"
    assert src.count(old) == 1, f"âncora init: {src.count(old)}"
    src = src.replace(old, new, 1)
    print("[2] _orn_handler instanciado")
else:
    print("[2] handler já instanciado")

# ── [3] Despachar MsgTypes 10-14 no handle_client ─────────────────────────
if "ORN_HELLO" not in src:
    # Âncora: bloco elif msg_type == MsgType.FILE_END:
    old = """                elif msg_type == MsgType.FILE_END:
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
                            print(f"\\n✔ [CONCLUÍDO] Arquivo salvo em: {dest.name}")
                            writer.write(FramingProtocol.encode_frame(MsgType.FILE_ACK, {"file_id": file_id, "success": True}))
                        else:
                            t["path"].unlink(missing_ok=True)
                            print(f"\\n✖ [CORROMPIDO] Falha de SHA-256 no arquivo {t['final_name']}!")
                            writer.write(FramingProtocol.encode_frame(MsgType.ERROR, {"error": "Falha na verificação de integridade"}))
                        await writer.drain()"""
    
    new = old + """

                # ── 6. ORN_RELAY HANDSHAKE (F1) ──────────────────────────
                elif msg_type == MsgType.ORN_HELLO:
                    await self._orn_handler.handle_orn_hello(meta, writer)

                # ── 7. ORN_RELAY INFERÊNCIA (F2) ─────────────────────────
                elif msg_type == MsgType.ORN_INFER_REQ:
                    await self._orn_handler.handle_orn_infer_req(meta, writer)"""
    
    assert src.count(old) == 1, f"âncora FILE_END: {src.count(old)}"
    src = src.replace(old, new, 1)
    print("[3] handlers ORN_HELLO e ORN_INFER_REQ registrados")
else:
    print("[3] handlers já registrados")

# ── [4] Validação ─────────────────────────────────────────────────────────
bak = SERVER.with_suffix(f".bak_{time.strftime('%Y%m%d_%H%M%S')}")
shutil.copy2(SERVER, bak)
SERVER.write_text(src, encoding="utf-8")

r = subprocess.run([sys.executable, "-m", "py_compile", str(SERVER)])
print(f"[4] py_compile: {'OK' if r.returncode == 0 else 'FAIL'}")

# Teste de import
r2 = subprocess.run([sys.executable, "-c", "from doxcom_sys.transport.server import NodeServer; print('OK')"],
                    capture_output=True, text=True)
print(f"[4] import NodeServer: {'OK' if r2.returncode == 0 else r2.stderr}")

sys.exit(0 if r.returncode == 0 and r2.returncode == 0 else 1)