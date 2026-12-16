# doxcom_sys/cli/cmd_orn.py
"""D1 — `sysutils doxnet orn-ask`: cliente de linha de comando do relay ORN.

Contrato com o painel Doxly (14_orn_ai_panel.lua, modo relay):
  entrada : --req <arquivo com o prompt>
  saída   : --resp <arquivo>; texto puro em sucesso, ou `ERROR: <CODE>: <msg>`
  escrita : atômica (tmp + replace) — o painel faz polling e trata "não vazio" como pronto
  exit    : 0 ok; códigos mapeados em EXIT_CODES (política informa-e-para: sem retry aqui)
"""
from __future__ import annotations

import asyncio
import os
import sys
import time
from pathlib import Path

import click

EXIT_CODES = {
    "SHA_DRIFT": 2, "SHA_UNAVAILABLE": 2,
    "PEER_GONE": 3, "DISCOVERY_FAILED": 3,
    "TIMEOUT": 4,
    "QUOTA": 5,
    "SERVER_OFFLINE": 6, "SERVER_ERROR": 6, "INFER_CRASH": 6, "HANDLER_ERROR": 6,
    "PROTOCOL": 7,
}


def exit_code_for(code: str) -> int:
    return EXIT_CODES.get(code, 1)


def _write_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + f".tmp{os.getpid()}")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def _fail(resp: Path, code: str, msg: str) -> int:
    one_line = " ".join(str(msg).split())[:300]
    _write_atomic(resp, f"ERROR: {code}: {one_line}")
    return exit_code_for(code)


async def orn_ask(target: str, req: Path, resp: Path, tokens: int = 256,
                  host_ip: str | None = None, timeout: float = 120.0) -> int:
    """Executa uma consulta e grava o resultado em `resp`. Devolve o exit code."""
    from doxcom_sys.transfer.orn_client import OrnClient, OrnClientError

    resp.unlink(missing_ok=True)                      # nunca devolver resposta velha
    try:
        prompt = req.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return _fail(resp, "REQ_UNREADABLE", f"{req}: {e}")

    t0 = time.time()
    try:
        client = OrnClient(target, timeout=timeout, host_ip=host_ip)
        result = await client.infer(prompt, max_tokens=tokens)
    except OrnClientError as e:
        return _fail(resp, e.code, e.message)
    except Exception as e:                            # nunca erro oculto
        return _fail(resp, "UNEXPECTED", f"{type(e).__name__}: {e}")

    text = result.get("text", "")
    if not text:
        return _fail(resp, "SERVER_ERROR", "resposta vazia do host")
    _write_atomic(resp, text)
    print(f"[ORN-ASK] ok {len(text)} chars em {time.time() - t0:.2f}s", file=sys.stderr)
    return 0


@click.command("orn-ask", help="Consulta o ORN de outro nó via doxcom (usado pelo painel Doxly).")
@click.argument("target")
@click.option("--req", "req_file", required=True, type=click.Path(dir_okay=False), help="Arquivo com o prompt.")
@click.option("--resp", "resp_file", required=True, type=click.Path(dir_okay=False), help="Arquivo de resposta.")
@click.option("--tokens", default=256, show_default=True, help="max_tokens da inferência.")
@click.option("--host-ip", default=None, help="IP fixo do host (pula o discovery; use com Tailscale/VPN).")
@click.option("--timeout", default=120.0, show_default=True, help="Segundos de espera pela inferência.")
def orn_ask_cmd(target, req_file, resp_file, tokens, host_ip, timeout):
    code = asyncio.run(orn_ask(target, Path(req_file), Path(resp_file), tokens, host_ip, timeout))
    sys.exit(code)


def register_orn(group):
    group.add_command(orn_ask_cmd)
