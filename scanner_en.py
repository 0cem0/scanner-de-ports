import socket

target = input("Target IP to scan: ")
first_port = int(input("First port: "))
last_port = int(input("Last port: "))
last_port += 1

for port in range(first_port, last_port):
    s = socket.socket()
    s.settimeout(0.1)
    result = s.connect_ex((target, port))
    s.close()

    if result == 0:
        print(f"Port {port}: open")
