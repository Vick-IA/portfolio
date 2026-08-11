"""Point d'entrée : démarre le serveur local de l'application.

Utilisé par lancer_app.command. Le serveur n'écoute que sur 127.0.0.1
(pas d'accès réseau externe) et sur le port 5002 — le 5001 est déjà pris
par les autres applications locales de cette installation (SyCV, Gestion École).
"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=False)
