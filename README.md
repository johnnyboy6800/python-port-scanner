# Port Scanner

Scanner de rede em Python que descobre dispositivos em uma rede local por ARP e verifica quais portas TCP estão abertas em cada um, tentando recuperar o banner do serviço.

## Requisitos

- Python 3
- [Scapy](https://scapy.net/) (`pip install scapy`)
- Permissão de root (o scan ARP usa sockets brutos)
- Uma interface de rede chamada `enp4s0` (está fixa no código)

## Instalação

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install scapy
```

## Uso

```bash
sudo python3 main.py
```

O script roda ao iniciar, sem argumentos de linha de comando: descobre os dispositivos da rede e escaneia as portas de cada um.

## Como funciona

1. **Descoberta (`descobrir_dispositivos`)** — envia um ARP request em broadcast para a rede `192.168.0.0/24` e cobre IP e MAC de cada dispositivo que responde.
2. **Varredura de portas (`escanear_portas`)** — para cada IP, testa as portas TCP de `1` a `65535` com timeout de 0,05s; portas que respondem são consideradas abertas.
3. **Banner (`obter_banner`)** — em portas abertas, tenta ler a resposta do serviço. Em 80/8080 envia um `HEAD / HTTP/1.1` para obter a identidade do servidor.

## Configuração

Os parâmetros principais estão fixos em `main.py` e precisam ser ajustados para o seu ambiente:

- `rede = "192.168.0.0/24"` (linha 6) — rede a ser descoberta
- `iface="enp4s0"` (linha 39) — interface de rede usada pelo Scapy
- `timeout=0.05` na varredura — aumente em links lentos para reduzir falsos negativos

## Limitações

- Scan de conexão TCP (não é SYN scan) e apenas TCP; UDP não é coberto.
- O tempo de espera de 0,05s é curto: em redes lentas portas abertas podem passar despercebidas.
- Varredura completa de 65535 portas por dispositivo, então pode demorar bastante.
- O arquivo `obter_banner.py` contém apenas um esboço; a implementação usada está em `main.py`.

## Aviso

Use apenas em redes que você administra ou para as quais tem autorização explícita. Varreduras não autorizadas podem violar leis e termos de serviço.
