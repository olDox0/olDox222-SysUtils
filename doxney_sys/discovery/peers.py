# doxney_sys/discovery/peers.py
"""
Gerenciamento de Peers locais, controle de TTL e resolução por Codinome.
Mantém a tabela de nós ativos na sub-rede sem persistência de estado transitório.
"""
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

@dataclass
class Peer:
    node_id: str
    codename: str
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
    """Tabela de vizinhança assíncrona com busca por Codinome."""
    def __init__(self, ttl_seconds: float = 15.0):
        self._peers: Dict[str, Peer] = {}
        self.ttl = ttl_seconds

    def register_peer(
        self,
        node_id: str,
        codename: str,
        name: str,
        ip: str,
        tcp_port: int,
        meta: Optional[dict] = None
    ) -> Peer:
        """Registra ou renova o heartbeat de um nó com seu codinome."""
        now = time.time()
        if node_id in self._peers:
            peer = self._peers[node_id]
            peer.last_seen = now
            peer.codename = codename.lower()
            peer.ip = ip
            peer.tcp_port = tcp_port
            if meta:
                peer.meta.update(meta)
        else:
            peer = Peer(
                node_id=node_id,
                codename=codename.lower(),
                name=name,
                ip=ip,
                tcp_port=tcp_port,
                last_seen=now,
                meta=meta or {}
            )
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
        """Retorna lista de nós ativos."""
        self.purge_expired()
        return list(self._peers.values())

    def find_peer(self, target: str) -> Optional[Peer]:
        """Busca nó ativo por Codinome exato, prefixo de ID ou IP."""
        query = target.strip().lower()
        self.purge_expired()
        for p in self._peers.values():
            if p.codename == query or p.node_id.lower().startswith(query) or p.ip == query:
                return p
        return None

if __name__ == "__main__":
    print("[TESTE] Validando PeerTable com Codinomes...")
    table = PeerTable()
    table.register_peer("a1b2c3d4", "apricot", "WinNode-olDox", "192.168.18.52", 47881)
    
    assert table.find_peer("apricot") is not None
    assert table.find_peer("a1b2") is not None
    assert table.find_peer("192.168.18.52") is not None
    print("[OK] Resolução por codinome, ID e IP validada com sucesso!")
