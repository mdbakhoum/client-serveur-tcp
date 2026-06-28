#coding:utf-8
import socket
import time

host, port = ('localhost', 5566)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    try:
        client_socket.connect((host, port))
        print("Connecté au serveur ! Tapez 'quitter' pour vous déconnecter. (Timeout: 60s)\n")
        
        while True:
            # Saisie et envoi du message
            message = input("[Client] -> ")
            if not message.strip():
                continue
                
            client_socket.sendall(message.encode("utf8"))
            
            if message.lower() == "quitter":
                print("Déconnexion ...")
                time.sleep(3)
                break
            
            # Attente de la réponse du serveur
            print("[En attente de la réponse du serveur ...]")
            reponse = client_socket.recv(1024).decode("utf8")
            
            if not reponse or reponse.lower() == "quitter":
                print("\n[Système] Connexion interrompue par le serveur.")
                break
                
            print(f"[Serveur] : {reponse}")

    except ConnectionRefusedError:
        print("Impossible de se connecter. Le serveur est-il allumé ?")
    except Exception as e:
        print(f"\nUne erreur est survenue : {e}")

print("Session client terminée.")
