# Scanner de ports / Port scanner

[Français](#français) | [English](#english)

## Français

Un petit scanner de ports TCP en Python. Il essaie de se connecter à chaque port d'une plage et affiche ceux qui sont ouverts.

### Prérequis

Python 3.6 ou plus récent. Aucune bibliothèque à installer.

### Utilisation

```bash
git clone https://github.com/0cem0/scanner-de-ports.git
cd scanner-de-ports
python scanner.py
```

Le script demande l'adresse IP, le premier port et le dernier port :

```text
Choisissez l'ip à scanner : 127.0.0.1
Premier port : 1
Dernier port : 1000
Port 445 : ouvert
```

### Fonctionnement

- `connect_ex` tente une connexion TCP et renvoie `0` si le port est ouvert.
- Le délai d'attente est de 0,1 seconde par port. Sur un réseau lent, un port ouvert peut être manqué : il suffit d'augmenter la valeur de `settimeout`.
- Les ports fermés ou filtrés ne sont pas affichés.

### Avertissement

À utiliser uniquement sur ses propres machines, dans un lab, ou avec une autorisation écrite.

## English

A small TCP port scanner written in Python. It tries to connect to each port in a range and prints the open ones.

### Requirements

Python 3.6 or later. No libraries to install.

### Usage

```bash
git clone https://github.com/0cem0/scanner-de-ports.git
cd scanner-de-ports
python scanner_en.py
```

The script asks for the IP address, the first port and the last port:

```text
Target IP to scan: 127.0.0.1
First port: 1
Last port: 1000
Port 445: open
```

### How it works

- `connect_ex` attempts a TCP connection and returns `0` if the port is open.
- The timeout is 0.1 seconds per port. On a slow network an open port may be missed: increase the `settimeout` value if needed.
- Closed or filtered ports are not printed.

### Disclaimer

Only use it on your own machines, in a lab, or with written permission.
