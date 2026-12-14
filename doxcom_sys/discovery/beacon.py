# doxney_sys/discovery/beacon.py
"""
Motor de Descoberta UDP (Broadcast) com SO_REUSEADDR no Windows.
Permite múltiplos processos escutando e transmitindo simultaneamente sem conflito 10048.
"""
import asyncio
import json
import socket
from typing import Callable, Optional
from doxcom_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxcom_sys.discovery.peers import PeerTable
from doxcom_sys.core.identity import NodeIdentity

class BeaconProtocol(asyncio.DatagramProtocol):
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
            pass

class DiscoveryBeacon:
    def __init__(
        self,
        identity: Optional[NodeIdentity] = None,
        node_name: Optional[str] = None,
        tcp_port: int = DEFAULT_DATA_PORT,
        udp_port: int = DEFAULT_DISCOVERY_PORT,
        peer_table: Optional[PeerTable] = None
    ):
        self.identity = identity or NodeIdentity.load_or_create()
        self.node_id = self.identity.node_id
        self.codename = self.identity.codename
        self.node_name = node_name or self.codename
        self.tcp_port = tcp_port
        self.udp_port = udp_port
        self.peers = peer_table or PeerTable()
        self._running = False
        self._broadcast_task: Optional[asyncio.Task] = None
        self._transport = None

    def _handle_packet(self, payload: dict, addr: tuple):
        sender_id = payload.get("node_id")
        if sender_id == self.node_id:
            return
        
        self.peers.register_peer(
            node_id=sender_id,
            codename=payload.get("codename", "unknown"),
            name=payload.get("name", "Unknown"),
            ip=addr[0],
            tcp_port=payload.get("tcp_port", self.tcp_port),
            meta=payload.get("meta", {})
        )

    def _create_bound_socket(self) -> socket.socket:
        """Cria socket reutilizável imune ao WinError 10048."""
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.setblocking(False)
        try:
            sock.bind(("0.0.0.0", self.udp_port))
        except Exception:
            pass
        return sock

    async def _broadcast_loop(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.setblocking(False)
        loop = asyncio.get_running_loop()

        # Calcula broadcast da sub-rede local (fallback para 255.255.255.255)
        import ipaddress
        local_ip = None
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        except Exception:
            pass
        targets = [("255.255.255.255", self.udp_port)]
        if local_ip:
            try:
                net = ipaddress.IPv4Network(f"{local_ip}/24", strict=False)
                targets.append((str(net.broadcast_address), self.udp_port))
            except Exception:
                pass

        packet = json.dumps({
            "magic": "DOXN", "version": 1,
            "node_id": self.node_id, "codename": self.codename,
            "name": self.node_name, "tcp_port": self.tcp_port,
            "meta": {"orn_relay": False}
        }).encode("utf-8")

        while self._running:
            for target in targets:
                try:
                    await loop.sock_sendto(sock, packet, target)
                except Exception:
                    pass
            await asyncio.sleep(2.5)

    async def start(self):
        self._running = True
        loop = asyncio.get_running_loop()
        sock = self._create_bound_socket()
        self._transport, _ = await loop.create_datagram_endpoint(
            lambda: BeaconProtocol(self._handle_packet),
            sock=sock
        )
        self._broadcast_task = asyncio.create_task(self._broadcast_loop())

    async def stop(self):
        self._running = False
        if self._broadcast_task:
            self._broadcast_task.cancel()
        if self._transport:
            self._transport.close()

if __name__ == "__main__":
    async def _test():
        b = DiscoveryBeacon()
        print(f"[TESTE] Beacon pronto: {b.codename}")
    asyncio.run(_test())
