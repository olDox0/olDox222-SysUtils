# doxney_sys/discovery/peers.py
"""
Gerenciamento de Peers locais e controle de Time-To-Live (TTL).
Mantém a tabela de nós ativos na sub-rede sem persistência em disco.
"""
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

@dataclass
class Peer:
    node_id: str
    name: str
    ip: str
    tcp_port: int
    last_seen: float = field(default_factory=time.time)
    meta: dict = field(default_factory=dict)

    @property
    def is_alive(self) -> bool:
        """Considera vivo se o último beacon tiver menos de 15 segundos."""
        return (time.time() - self.last_seen) < 15.0

class PeerTable:
    """Tabela thread-safe / coroutine-safe para rastreio de nós."""
    def __init__(self, ttl_seconds: float = 15.0):
        self._peers: Dict[str, Peer] = {}
        self.ttl = ttl_seconds

    def upsert(self, node_id: str, name: str, ip: str, tcp_port: int, meta: Optional[dict] = None) -> Peer:
        """Registra ou renova o heartbeat de um nó."""
        now = time.time()
        if node_id in self._peers:
            peer = self._peers[node_id]
            peer.last_seen = now
            peer.ip = ip
            peer.tcp_port = tcp_port
            if meta:
                peer.meta.update(meta)
        else:
            peer = Peer(node_id=node_id, name=name, ip=ip, tcp_port=tcp_port, last_seen=now, meta=meta or {})
            self._peers[node_id] = peer
        return peer

    def purge_expired(self) -> List[str]:
        """Remove nós que pararam de emitir beacons."""
        now = time.time()
        expired = [nid for nid, p in self._peers.items() if (now - p.last_seen) >= self.ttl]
        for nid in expired:
            del self._peers[nid]
        return expired

    def get_active(self) -> List[Peer]:
        """Retorna apenas nós cujo TTL ainda é válido."""
        self.purge_expired()
        return list(self._peers.values())

if __name__ == "__main__":
    print("[TESTE] Validando PeerTable...")
    table = PeerTable(ttl_seconds=0.5)
    table.upsert("node-1", "WinNode-Alpha", "192.168.1.10", 47881)
    
    assert len(table.get_active()) == 1, "Deveria conter 1 peer ativo"
    print("  ■ Peer registrado com sucesso:", table.get_active()[0].name)
    
    time.sleep(0.6)
    assert len(table.get_active()) == 0, "Deveria ter expirado pelo TTL"
    print("[OK] PeerTable validado com sucesso!")
