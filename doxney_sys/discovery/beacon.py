# doxney_sys/discovery/beacon.py
"""
Motor de Descoberta UDP (Broadcast) para Windows / Python 3.12.
Implementa o protocolo assíncrono para emissão e recepção contínua de beacons.
"""
import asyncio
import json
import socket
import uuid
from typing import Callable, Optional
from doxney_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxney_sys.discovery.peers import PeerTable

class BeaconProtocol(asyncio.DatagramProtocol):
    """Protocolo de recebimento Datagram assíncrono para o EventLoop."""
    def __init__(self, on_message: Callable[[dict, tuple], None]):
        self.on_message = on_message
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data: bytes, addr: tuple):
        try:
            payload = json.loads(data.decode("utf-8"))
            if payload.get("magic") == "DOXN":
                self.on_message(payload, addr)
        except Exception:
            pass  # Ignora pacotes de rede corrompidos ou alheios ao protocolo

class DiscoveryBeacon:
    def __init__(
        self,
        node_name: str,
        tcp_port: int = DEFAULT_DATA_PORT,
        udp_port: int = DEFAULT_DISCOVERY_PORT,
        peer_table: Optional[PeerTable] = None
    ):
        self.node_id = str(uuid.uuid4())[:8]
        self.node_name = node_name
        self.tcp_port = tcp_port
        self.udp_port = udp_port
        self.peers = peer_table or PeerTable()
        self._running = False
        self._broadcast_task: Optional[asyncio.Task] = None
        self._transport = None

    def _handle_packet(self, payload: dict, addr: tuple):
        """Processa pacote recebido e descarta o próprio beacon."""
        sender_id = payload.get("node_id")
        if sender_id == self.node_id:
            return  # Ignora o próprio eco de broadcast
        
        ip = addr[0]
        self.peers.upsert(
            node_id=sender_id,
            name=payload.get("name", "Unknown"),
            ip=ip,
            tcp_port=payload.get("tcp_port", self.tcp_port),
            meta=payload.get("meta", {})
        )

    def _create_sender_socket(self) -> socket.socket:
        """Configura socket Windows com permissão de broadcast."""
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.setblocking(False)
        return sock

    async def _broadcast_loop(self):
        """Loop que emite a presença do nó a cada 3 segundos."""
        sock = self._create_sender_socket()
        loop = asyncio.get_running_loop()
        
        while self._running:
            packet = json.dumps({
                "magic": "DOXN",
                "version": 1,
                "node_id": self.node_id,
                "name": self.node_name,
                "tcp_port": self.tcp_port
            }).encode("utf-8")
            
            try:
                await loop.sock_sendto(sock, packet, ("255.255.255.255", self.udp_port))
            except Exception as e:
                # Typhon Diag: Alerta em caso de bloqueio no socket local
                pass
            
            await asyncio.sleep(3.0)

    async def start(self):
        """Inicia escuta passiva e emissão ativa."""
        self._running = True
        loop = asyncio.get_running_loop()
        
        # Cria endpoint receptor no Windows
        self._transport, _ = await loop.create_datagram_endpoint(
            lambda: BeaconProtocol(self._handle_packet),
            local_addr=("0.0.0.0", self.udp_port),
            reuse_port=False  # No Windows, reuse_port não é suportado da mesma forma que SO_REUSEADDR
        )
        self._broadcast_task = asyncio.create_task(self._broadcast_loop())

    async def stop(self):
        """Finaliza emissões e fecha sockets graciosamente."""
        self._running = False
        if self._broadcast_task:
            self._broadcast_task.cancel()
        if self._transport:
            self._transport.close()

if __name__ == "__main__":
    async def _test():
        print("[TESTE] Iniciando DiscoveryBeacon em teste cooperativo...")
        b1 = DiscoveryBeacon("Node-Alpha", udp_port=47880)
        b2 = DiscoveryBeacon("Node-Beta", udp_port=47880)
        
        # Teste conceitual de inicialização
        assert b1.node_id != b2.node_id
        print(f"[OK] Identidades geradas: Alpha={b1.node_id} | Beta={b2.node_id}")
    
    asyncio.run(_test())
