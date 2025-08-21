#Varredura Inicial
 #Comando utilizado:

nmap -p- -sS 10.10.10.10 -oN initial_scan.txt

# Resultados principais:
# - Porta 135/tcp -> open msrpc
# - Porta 5040/tcp -> open unknown
# - porta 7680/tcp -> open pando_pub


# Enumeração Detalhada:
# RPC (135/tcp):
nmap -sV -sC -p135 10.10.10.10 -oN rpc_scan.txt
