Monitor de IPs (Python)

Script em Python desenvolvido e testado em ambiente **Linux (Debian)** para verificar a conectividade de endereços IP via `ping` e gerar um relatório automático em `relatorio.txt`.

Como usar
1. Adicione os endereços IP no arquivo `ips.txt` (um por linha).
2. No terminal, execute:
   ```bash
   python3 monitor.py

O que o projeto faz
- Lê uma lista de endereços IP a partir do arquivo `ips.txt`.
- Testa a conectividade de cada IP usando o comando `ping`.
- Registra os resultados no arquivo `relatorio.txt`.

Tecnologias utilizadas
- Python 3
- Linux (Debian)
- Git e GitHub (autenticação via SSH)
