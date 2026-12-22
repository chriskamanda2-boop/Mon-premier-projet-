import socket


cible = input("IP a scanner : ")
print("je scanne", cible)


for port in[21, 22, 23, 80, 443, 8080]:
    s = socket.socket()
    s.settimeout(3)
    resultat = s.connect_ex((cible, port))
    if resultat == 0:
        print(f"port {port} : OUVERT")
    else:
        print(f"port {port} : FERME")
    s.close()


print("scan fini !")
