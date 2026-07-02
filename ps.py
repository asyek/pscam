import subprocess
import socket

resultado = subprocess.run(
    ["ipconfig"],
    capture_output=True,
    text=True
)

for linha in resultado.stdout.splitlines():
    if "IPv4" in linha:
        ip = linha.split(":")[-1].strip()
        print(f"IP: {ip}")

for porta in range(1, 6000):
    print(f"Testando porta {porta}")

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.1)

    resultado = s.connect_ex((ip, porta))

    if resultado == 0:
        print(f"Porta {porta} aberta")

    s.close()