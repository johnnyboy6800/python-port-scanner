#lib sockets para conexões
import socket
from scapy.all import ARP, Ether, srp

#insira sua rede local
rede = "192.168.0.0/24" 

def obter_banner(alvo, porta):
    try: 
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(2)
            client.connect((alvo, porta))

            if porta in (80, 8080):
                requisicao = (
                    f"HEAD / HTTP/1.1\r\n"
                    f"Host: {alvo}\r\n"
                    f"Connection: close\r\n\r\n"
                )

                client.sendall(requisicao.encode())
            
            banner = client.recv(2048)

            if not banner:
                return "Sem resposta de banner"

            return banner.decode(errors="replace").strip()

    except socket.timeout:
        return "Timeout"

    except OSError:
        return "Erro na conexão"

#esta função irá procurar por endereços ip na sua rede local, também identifica endereços mac
def descobrir_dispositivos(rede):
    pacote = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=rede)
    respostas, sem_resposta = srp(
        pacote,
        iface="enp4s0",
        timeout=5,
        retry=2,
        verbose=False
    )   
    dispositivos = []

    for enviado, recebido in respostas:
        dispositivos.append({
            "ip": recebido.psrc,
            "mac": recebido.hwsrc
        })
    return dispositivos


dispositivos = descobrir_dispositivos(rede)


#dicionario para indicar qual serviço provavelmente esta escutando a porta 
portas_e_seus_servicos = portas = {
    20: "FTP - Data Transfer",
    21: "FTP - Control",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP Server",
    68: "DHCP Client",
    80: "HTTP",
    110: "POP3",
    123: "NTP",
    143: "IMAP",
    161: "SNMP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP Alternative",
    8443: "HTTPS Alternative",
    27017: "MongoDB"
}

#função responsavel por escanear endereços ip em busca de portas abertas
def escanear_portas(alvo):
    print(f"\nIniciando escaneamento:{alvo}")

    for porta in range(1, 65535):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(0.05)
            if client.connect_ex((alvo, porta)) == 0:
                servico = portas_e_seus_servicos.get(porta, "Serviço desconhecido")
                banner = obter_banner(alvo, porta)
                print(f"[+] Porta {porta} aberta | {servico} | Banner: {banner}")

for dispositivo in dispositivos:
    ip = dispositivo["ip"]
    mac = dispositivo["mac"]
    print(f"\nDispositivo encontrado: {ip} | MAC: {mac}")

    escanear_portas(ip)