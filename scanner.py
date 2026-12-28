import socket

cible = input("Choisissez l'ip à scanner : ")
first_port = int(input("Premier port : "))
last_port = int(input("Dernier port : "))
last_port += 1

for port in range(first_port, last_port):
    s = socket.socket()
    s.settimeout(0.1)
    resultat = s.connect_ex((cible, port))
    s.close()

    if resultat == 0:
        print(f"Port {port} : ouvert")
