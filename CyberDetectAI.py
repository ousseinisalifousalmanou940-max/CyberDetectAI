
import socket
#Adresse de notre ordinateur
ip="127.0.0.1"

#Listes des ports a verifier
ports=[80,443,8080]

print("======CBERDETECT======")
print('Analyse de :',ip)

for port in ports:
    connexion= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    connexion.settimeout(1)
    resultat=connexion.connect_ex((ip,port))
    if resultat==0:
        print(f"Port {port} : OUVERT")
    else:
        print(f"Port {port} : FERME")
    connexion.close()