# -*- coding: utf-8 -*-
# android_sys/core/audio_monitor.py
"""
Horus: Monitor de Eventos de Foco de Áudio (AudioMonitor).

Polling de 'adb shell dumpsys audio' em intervalo configurável,
detectando transições AUDIOFOCUS_GAIN <-> AUDIOFOCUS_LOSS e
imprimindo no terminal em tempo real.

Uso previsto:
  sysutils android audio monitor --interval 1.0 --duration 60
"""
from __future__ import annotations
import time
from typing import Callable, Dict, List, Optional


def snapshot_focus_state() -> Dict:
    """
    Captura o estado atual do foco de áudio via dumpsys.
    Devolve dict com chave 'focus_stack' (lista) e 'timestamp'.
    """
    raise NotImplementedError("RIT-B: implementar snapshot_focus_state.")


def diff_focus_states(
    prev: Dict,
    curr: Dict,
) -> List[Dict]:
    """
    Compara dois snapshots e devolve eventos de transição:
      [{"event": "GAIN"|"LOSS"|"DUCK", "package": str, "at": float}, ...]
    """
    raise NotImplementedError("RIT-B: implementar diff_focus_states.")


def monitor_focus(
    interval: float = 1.0,
    duration: float = 60.0,
    on_event: Optional[Callable[[Dict], None]] = None,
) -> List[Dict]:
    """
    Loop de monitoramento por 'duration' segundos.
    Se on_event for fornecido, chama-o a cada transição detectada.
    Retorna a lista completa de eventos capturados.
    """
    raise NotImplementedError("RIT-B: implementar monitor_focus.")


def format_event(event: Dict) -> str:
    """Formata um evento para exibição no terminal (com cor opcional)."""
    raise NotImplementedError("RIT-B: implementar format_event.")

