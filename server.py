#coding:utf-8
import socket
import threading
import time
import sys


active_connections = [] # liste de toutes les connexions clients actives
server_running = True # Serveur ouvert par défaut

class ClientHandler(threading.Thread):
    def __init__(self, conn, address):
        super().__init__()
        self.conn = conn
        self.address = address
        self.conn.settimeout(60.0) # Déconnexion automatique après 60s d'inactivité

    def run(self):
        print(f"\n[Système] Session ouverte avec {self.address}, (Timeout: 60s)")
        active_connections.append(self.conn)
        try:
            while server_running:
                try:
                    # Attente du message du client ...
                    data = self.conn.recv(1024).decode("utf8")

                    if not data or data.lower() == "quitter":
                        print(f"\n[Système] Le client {self.address} a quitté.")
                        break

                    print(f"\n[Client {self.address}] : {data}")

                except socket.timeout:
                    # Exception levée si les 60 secondes sont écoulées
                    print(f"\n[Système] Inactivité détectée avec {self.address}. Expulsion du client ...")
                    # On tente de prévenir le client avant de couper
                    try: 
                        self.conn.sendall("Déconnexion dans 5s ...".encode("utf8"))
                        time.sleep(5)
                        self.conn.sendall("quitter".encode("utf8"))
                    except: 
                        pass
                    break
                except socket.error:
                    # Gère le cas où la socket est fermée brutalement par le serveur
                    break

                # Réponse du serveur
                reponse = input("[Serveur] -> ")
                if reponse.lower() == "quitter":
                    print(f"\n[Système] Vous avez fermé la connexion avec {self.address} ...")
                    break
                
                try:
                    self.conn.sendall(reponse.encode("utf8")) # Envoie de la réponse du serveur
                except:
                    break

        except Exception as e:
            print(f"\n[Erreur] Problème avec le client {self.address} : {e}")
        finally:
            self.conn.close()
            if self.conn in active_connections:
                active_connections.remove(self.conn)

# Thread dédié uniquement à accepter les connexions clients en arrière-plan
def accept_connections(server_socket):
    while server_running:
        try:
            # Un timeout pour vérifier régulièrement si 'server_running' est passé à False
            server_socket.settimeout(1.0) 
            conn, address = server_socket.accept()
            thread = ClientHandler(conn, address)
            thread.start()
        except socket.timeout:
            continue # On recommence la boucle pour revérifier 'server_running'
        except socket.error:
            break # Le serveur s'arrête

# Initialisation du serveur
host, port = ('', 5566)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# setsockopt(), pour éviter l'erreur 'Address already in use' lorsqu'on relance le serveur
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((host, port))
server_socket.listen(5)

print("Le serveur est démarré et écoute sur le port 5566 ...")
print ("Tapez 'fermer' pour l'éteindre.")

# Lancement du gestionnaire de threads
listener_thread = threading.Thread(target=accept_connections, args=(server_socket,))
listener_thread.start()

# Boucle pour contrôler le comportement du serveur via sa console
while server_running:
    commande = input()
    if commande.strip().lower() == "fermer":
        print("\n[Système] Fermeture du serveur demandée ...")
        server_running = False

        # Avertir les clients de la ferméture, avec compte à rebours de 10 secondes
        for i in range(10, -1, -1):
            print(f"\r[Système] Le serveur va fermer dans {i} seconde(s) ...", end="", flush=True)
            time.sleep(1)
        # Déconnexion de tous les clients actuellement en ligne
        for conn in list(active_connections):
            try:
                conn.sendall("quitter".encode("utf8"))
                conn.close()
            except:
                pass
        
        # Fermeture de la socket principale d'écoute
        server_socket.close()
        break

print("\n[Système] Serveur éteint avec succès. À bientôt !")
sys.exit(0)
