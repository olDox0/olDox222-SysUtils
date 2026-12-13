# android_sys/core/hermes_android.py
"""Coletor de telemetria Android via logcat (Hermes + Hórus)."""
from __future__ import annotations
import json
import re
import subprocess
import threading
from pathlib import Path
from typing import Callable, Optional
from android_sys.core import adb_manager
from android_sys.core import sdk_installer

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = PROJECT_ROOT / ".doxoade" / "websys" / "sysutils_gui"
TAG = "BenzaitenMobile"

_RT_RE = re.compile(r"\[HERMES_RT\] action=(\S+) rt_ms=(\d+)")
_TEL_RE = re.compile(r"\[HERMES_TELEMETRY\] (.*)")
_ERR_RE = re.compile(r"\[HERMES_ERR\] (.*)")


def _write(channel: str, line: str) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with (LOG_DIR / f"{channel}.log").open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def stream_telemetry(target: str, on_event: Optional[Callable] = None,
                     stop: Optional[threading.Event] = None) -> None:
    """
    Lê `adb logcat -s BenzaitenMobile:V` em stream e grava em runtime/error.log.
    on_event(dict) é chamado a cada métrica parseada.
    """
    adb = str(sdk_installer.get_binary_paths()["adb"])
    cmd = [adb, "-s", target, "logcat", "-v", "time", "-s", f"{TAG}:V"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, encoding="utf-8")
    stop = stop or threading.Event()
    try:
        for raw in proc.stdout:
            if stop.is_set():
                break
            line = raw.rstrip()
            m = _RT_RE.search(line)
            if m:
                ev = {"kind": "roundtrip", "action": m.group(1), "rt_ms": int(m.group(2))}
                _write("runtime", f"[RT] {ev['action']} rt_ms={ev['rt_ms']}")
                if on_event: on_event(ev)
                continue
            m = _TEL_RE.search(line)
            if m:
                try:
                    payload = json.loads(m.group(1))
                    _write("runtime", f"[TEL] {json.dumps(payload)}")
                    if on_event: on_event({"kind": "telemetry", "data": payload})
                except Exception:
                    _write("error", f"[TEL_PARSE_FAIL] {m.group(1)[:200]}")
                continue
            m = _ERR_RE.search(line)
            if m:
                _write("error", f"[ERR] {m.group(1)}")
                if on_event: on_event({"kind": "error", "msg": m.group(1)})
    finally:
        proc.terminate()


def start_collector(target: str, on_event: Optional[Callable] = None) -> tuple[threading.Thread, threading.Event]:
    stop = threading.Event()
    t = threading.Thread(target=stream_telemetry, args=(target, on_event, stop),
                         daemon=True, name="hermes-telemetry")
    t.start()
    return t, stop
