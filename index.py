#Varredura Inicial
 #Comando utilizado:

nmap -p- -sS 10.10.10.10 -oN initial_scan.txt

# Resultados principais:
# - Porta 135/tcp -> open msrpc
# - Porta 5040/tcp -> open unknown
# - porta 7680/tcp -> open pando_pub
