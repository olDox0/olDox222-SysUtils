# -*- coding: utf-8 -*-
"""F2-relay: ORN_INFER_REQ -> bridge --direct (subprocess crash-isolado)."""
import json, shutil, subprocess, sys, time
from pathlib import Path

HANDLER = Path(r"C:\Users\Victor Alexandre\Documents\Sysutils_proj\doxcom_sys\transport\orn_server_handler.py")
CFG = Path.home() / ".doxoade" / "orn_panel.json"

src = HANDLER.read_text(encoding="utf-8")
if "_bridge_query" in src:
    print("[i] handler já usa bridge --direct")
    sys.exit(0)

anchor = "    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:"
i = src.find(anchor)
assert i > 0, "âncora handle_orn_infer_req não encontrada"

NEW = '''    # ── F2-relay: relay consultante via bridge --direct (crash-isolado) ─────
    def _load_contract(self):
        import json as _j, os as _os
        from pathlib import Path as _P
        p = _P(_os.environ.get("USERPROFILE") or _os.environ.get("HOME") or ".") / ".doxoade" / "orn_panel.json"
        try:
            return _j.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return None

    @staticmethod
    def _cleanup(*paths):
        for p in paths:
            try:
                p.unlink(missing_ok=True)
            except Exception:
                pass

    async def _bridge_query(self, prompt, max_tokens, timeout_s, req_id):
        """Spawn bridge --direct em subprocess isolado (segfault morre lá, não aqui).
        Retorna (text, None, None) ou (None, code, msg)."""
        import asyncio as _aio, os as _os, subprocess as _sp, uuid as _uu
        from pathlib import Path as _P
        cfg = self._load_contract()
        if not cfg or not cfg.get("python") or not cfg.get("bridge"):
            return None, "SERVER_OFFLINE", "contrato orn_panel.json ausente/incompleto"
        ipc = _P(_os.environ.get("USERPROFILE") or _os.environ.get("HOME") or ".") / ".doxoade" / "orn_relay"
        ipc.mkdir(parents=True, exist_ok=True)
        tag = f"{req_id}_{_uu.uuid4().hex[:8]}"
        req_f, resp_f = ipc / f"req_{tag}.txt", ipc / f"resp_{tag}.txt"
        req_f.write_text(prompt, encoding="utf-8")
        if resp_f.exists():
            resp_f.unlink()
        flags = getattr(_sp, "CREATE_NO_WINDOW", 0) if _os.name == "nt" else 0
        proc = await _aio.create_subprocess_exec(
            cfg["python"], cfg["bridge"],
            "--req", str(req_f), "--resp", str(resp_f),
            "--tokens", str(int(max_tokens)), "--direct",
            cwd=cfg.get("workdir") or None,
            stdout=_aio.subprocess.DEVNULL, stderr=_aio.subprocess.DEVNULL,
            creationflags=flags)
        try:
            await _aio.wait_for(proc.wait(), timeout=timeout_s)
        except _aio.TimeoutError:
            proc.kill()
            await proc.wait()
            self._cleanup(req_f, resp_f)
            return None, "TIMEOUT", f"bridge --direct excedeu {timeout_s}s"
        text = resp_f.read_text(encoding="utf-8", errors="replace") if resp_f.exists() else ""
        self._cleanup(req_f, resp_f)
        if not text:
            return None, "INFER_CRASH", f"bridge morreu sem resposta (rc={proc.returncode})"
        if text.startswith("ERROR:"):
            return None, "SERVER_ERROR", text[6:].strip()[:200]
        return text, None, None

    async def handle_orn_infer_req(self, meta: dict, writer: asyncio.StreamWriter) -> None:
        """Processa ORN_INFER_REQ — relay consultante via bridge --direct."""
        req_id = meta.get("req_id", "unknown")
        prompt = meta.get("prompt", "")
        max_tokens = meta.get("max_tokens", 256)
        timeout_s = meta.get("timeout_s", 120)
        print(f"[ORN] REQ {req_id}: prompt={len(prompt)} chars, max_tokens={max_tokens}")
        t0 = time.time()
        try:
            text, code, msg = await self._bridge_query(prompt, max_tokens, timeout_s, req_id)
            elapsed = time.time() - t0
            if text is not None:
                frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_RESP, {
                    "req_id": req_id, "text": text,
                    "elapsed_s": round(elapsed, 3), "tokens": 0})
                print(f"[ORN] RESP {req_id}: {len(text)} chars em {elapsed:.2f}s")
            else:
                frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, {
                    "req_id": req_id, "code": code, "msg": msg})
                print(f"[ORN] ERR {req_id} [{code}] após {elapsed:.2f}s: {msg}")
            writer.write(frame)
            await writer.drain()
        except Exception as e:
            elapsed = time.time() - t0
            frame = FramingProtocol.encode_frame(MsgType.ORN_INFER_ERR, {
                "req_id": req_id, "code": "HANDLER_ERROR",
                "msg": f"{type(e).__name__}: {e}"[:200]})
            writer.write(frame)
            await writer.drain()
            print(f"[ORN] ERR {req_id} após {elapsed:.2f}s: {e}")
'''
shutil.copy2(HANDLER, HANDLER.with_suffix(f".bak_{time.strftime('%Y%m%d_%H%M%S')}"))
src = src[:i] + NEW
HANDLER.write_text(src, encoding="utf-8")
print("[1] handler reescrito: ORN_INFER_REQ → bridge --direct")

r = subprocess.run([sys.executable, "-m", "py_compile", str(HANDLER)], capture_output=True, text=True)
print(f"[2] py_compile: {'OK' if r.returncode == 0 else r.stderr}")
sys.exit(r.returncode)