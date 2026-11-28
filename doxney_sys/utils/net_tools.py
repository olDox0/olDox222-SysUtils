# doxney_sys/utils/net_tools.py
"""
Utilitário de Diagnóstico de Interfaces e IPs de Rede Local.
Multiplataforma: Windows, Linux e Android (Termux).
"""
import socket

def get_local_ip() -> str:
    """
    Identifica o IP da interface de rede local ativa conectada à sub-rede.
    Funciona no Windows, Linux e Termux sem necessidade de internet externa.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Não estabelece conexão real, apenas força o SO a selecionar a interface de saída
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
    except Exception:
        try:
            ip = socket.gethostbyname(socket.gethostname())
        except Exception:
            ip = "127.0.0.1"
    finally:
        s.close()
    return ip

if __name__ == "__main__":
    print(f"[TESTE] IP Local detectado: {get_local_ip()}")
