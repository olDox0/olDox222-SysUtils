# -*- coding: utf-8 -*-
"""Patch manual robusto: adiciona handlers ORN_* ao server.py do doxcom_sys."""
import re, shutil, subprocess, sys, time
from pathlib import Path

SERVER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\server.py")
src = SERVER.read_text(encoding="utf-8")
bak = SERVER.with_suffix(f".bak_{time.strftime('%Y%m%d_%H%M%S')}")
shutil.copy2(SERVER, bak)
changes = 0

# ── [1] Import do OrnServerHandler (após import do framing) ─────────────
anchor1 = "from doxcom_sys.transport.framing import FramingProtocol, MsgType"
if "OrnServerHandler" not in src and anchor1 in src:
    src = src.replace(anchor1, anchor1 + "\nfrom doxcom_sys.transport.orn_server_handler import OrnServerHandler", 1)
    changes += 1
    print("[1] import OrnServerHandler adicionado")
else:
    print("[1] import já presente ou âncora ausente")

# ── [2] Instanciar handler no __init__ (após self._transfers) ────────────
anchor2 = "self._transfers = {}"
if "self._orn_handler" not in src and anchor2 in src:
    # Encontra a linha completa e adiciona depois
    idx = src.find(anchor2)
    end_of_line = src.find("\n", idx)
    insert = "\n        self._orn_handler = OrnServerHandler()  # Handler ORN_* (F1)"
    src = src[:end_of_line] + insert + src[end_of_line:]
    changes += 1
    print("[2] _orn_handler instanciado")
else:
    print("[2] handler já instanciado ou âncora ausente")

# ── [3] Adicionar elif ORN_HELLO e ORN_INFER_REQ após o bloco FILE_END ──
# Âncora: o "await writer.drain()" que fecha o bloco FILE_END
# Procuramos o padrão específico do FILE_END (com "Falha na verificação")
anchor3 = 'FramingProtocol.encode_frame(MsgType.ERROR, {"error": "Falha na verificação de integridade"})'
if "ORN_HELLO" not in src and anchor3 in src:
    # Encontra o await writer.drain() após essa linha
    idx = src.find(anchor3)
    # Pula para o próximo "await writer.drain()"
    drain_idx = src.find("await writer.drain()", idx)
    if drain_idx > 0:
        end_of_drain = src.find("\n", drain_idx)
        new_handlers = """

                # ── 6. ORN_RELAY HANDSHAKE (F1) ──────────────────────────
                elif msg_type == MsgType.ORN_HELLO:
                    await self._orn_handler.handle_orn_hello(meta, writer)

                # ── 7. ORN_RELAY INFERÊNCIA (F2) ─────────────────────────
                elif msg_type == MsgType.ORN_INFER_REQ:
                    await self._orn_handler.handle_orn_infer_req(meta, writer)"""
        src = src[:end_of_drain] + new_handlers + src[end_of_drain:]
        changes += 1
        print("[3] handlers ORN_HELLO e ORN_INFER_REQ registrados")
    else:
        print("[3] ❌ não encontrei 'await writer.drain()' após FILE_END")
else:
    print("[3] handlers já registrados ou âncora ausente")

# ── [4] Salva e valida ───────────────────────────────────────────────────
if changes > 0:
    SERVER.write_text(src, encoding="utf-8")
    print(f"\n[4] {changes} alteração(ões) aplicadas")
else:
    print("\n[4] nenhuma alteração necessária")

r = subprocess.run([sys.executable, "-m", "py_compile", str(SERVER)], capture_output=True, text=True)
print(f"[5] py_compile server.py: {'OK' if r.returncode == 0 else r.stderr}")

r2 = subprocess.run([sys.executable, "-c", "from doxcom_sys.transport.server import NodeServer; print('OK')"],
                    capture_output=True, text=True)
print(f"[5] import NodeServer: {'OK' if r2.returncode == 0 else r2.stderr[:200]}")

ok = r.returncode == 0 and r2.returncode == 0
print("\n✅ PRONTO" if ok else "❌ falhas")
sys.exit(0 if ok else 1)