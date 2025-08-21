#Varredura Inicial
 #Comando utilizado:

nmap -p- -sS 8.8.8.8 -oN initial_scan.txt

# Resultados principais:
# - Porta 135/tcp -> open msrpc
# - Porta 5040/tcp -> open unknown
# - porta 7680/tcp -> open pando_pub


# Enumeração Detalhada:
# RPC (135/tcp)-
nmap -sV -sC -p135 8.8.8.8 -oN rpc_scan.txt



#Porta 5040/tcp
nmap -sV -sC -p5040 8.8.8.8 -oN port5040_scan.txt


#Conclusão
# O alvo 8.8.8.8 possui 3 portas abertas.
# A porta 135/tcp(MSRPC) pode indicar serviços sensíveis do windows expostos, comums em ataques de latereal movement.
# A porta 5040/tcp ainda precisa de melhor identificação.
# A porta 7680/tcp(Windows Update Delivery Optimization) geralmente não deveria estar acessível externamente.