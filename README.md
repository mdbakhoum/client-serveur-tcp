# 🌐 Application de Messagerie Réseau (Client/Serveur TCP) en Python

Une application de messagerie en ligne de commande basée sur l'architecture **Client/Server TCP**, développée nativement en Python. Le serveur exploite le multi-threading pour gérer plusieurs clients simultanément et intègre des fonctions de sécurité comme la déconnexion automatique en cas d'inactivité.

---

## Fonctionnalités

*   **Architecture Multithread :** Le serveur peut accepter et gérer plusieurs connexions clients en parallèle grâce au module `threading`.
*   **Échanges en Temps Réel :** Discussion bidirectionnelle synchrone entre le client et le serveur.
*   **Gestion du Timeout :** Déconnexion automatique du client après **20 secondes** d'inactivité pour libérer les ressources du serveur.
*   **Administration à Distance :**
    *   Le client peut quitter la session à tout moment en tapant `quitter`.
    *   L'administrateur peut arrêter proprement le serveur et déconnecter tous les clients actifs en tapant `fermer`.
*   **Gestion Propre des Sockets :** Réutilisation immédiate des ports réseau (évite l'erreur courante `Port already in use`).

---

## Prérequis

L'application utilise uniquement la bibliothèque standard de Python. Aucune dépendance externe n'est requise.

*   **Python 3.x** installé sur votre machine.

---

## Installation et Utilisation

### 1. Cloner le projet
```bash
git clone https://github.com
cd VOTRE_REPOSITORIE
```

### 2. Démarrer le Serveur
Ouvrez un premier terminal et lancez le script du serveur :
```bash
python server.py
```
*Le serveur se met en attente de connexions sur le port `5566`.*

### 3. Démarrer un Client
Ouvrez un second terminal (ou une autre machine sur le même réseau) et lancez le script client :
```bash
python client.py
```

---

## Commandes Disponibles

### Côté Client
*   `quitter` : Ferme proprement la session du client et coupe la connexion avec le serveur.

### Côté Serveur (Console d'administration)
*   `fermer` : Notifie tous les clients connectés, ferme toutes les sockets ouvertes et arrête le programme proprement.

---

## Structure du Projet

```text
├── server.py      # Script du serveur (gestion des threads, timeout, commandes admin)
├── client.py      # Script du client (connexion TCP et envoi de messages)
└── README.md      # Documentation du projet
```

---

## Licence

Distribué sous la licence MIT. Voir `LICENSE` pour plus d'informations.
