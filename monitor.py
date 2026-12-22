
from datetime import datetime
import subprocess

with open("ips.txt", "r", encoding="utf-8") as arquivo:
  ips = [linha.strip() for linha in arquivo if linha.strip()]

data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
resultados = [f"Verificação em: {data_hora}"]

for ip in ips:
    resposta = subprocess.run(
       ["ping", "-c", "1", "-W", "1", ip],
       stdout=subprocess.DEVNULL,
       stderr=subprocess.DEVNULL,
    )
    status = "ONLINE" if resposta.returncode == 0 else "OFFLINE"
    linha = f"{ip} -> {status}"
    print(linha)
    resultados.append(linha)

with open("relatorio.txt", "w", encoding="utf-8") as saida:
    saida.write("\n".join(resultados) + "\n")

print("\nRelatório salvo em relatorio.txt")

