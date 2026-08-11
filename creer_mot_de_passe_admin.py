"""Définit (ou redéfinit) le mot de passe d'administration du portfolio.

En local, à lancer une fois avant la première utilisation, et à nouveau
chaque fois que tu veux changer le mot de passe :

    python3 creer_mot_de_passe_admin.py

Sur Render (disque non persistant), utilise plutôt --hash-seul pour
générer un hash à coller tel quel dans la variable d'environnement
ADMIN_PASSWORD_HASH (Render > Environment) :

    python3 creer_mot_de_passe_admin.py --hash-seul
"""
import getpass
import sys

from werkzeug.security import generate_password_hash

hash_seul = "--hash-seul" in sys.argv

mot_de_passe = getpass.getpass("Nouveau mot de passe admin : ")
confirmation = getpass.getpass("Confirme le mot de passe : ")

if mot_de_passe != confirmation:
    print("Les deux mots de passe ne correspondent pas. Rien n'a été changé.")
    raise SystemExit(1)

if len(mot_de_passe) < 8:
    print("Le mot de passe doit faire au moins 8 caractères.")
    raise SystemExit(1)

hash_genere = generate_password_hash(mot_de_passe)

if hash_seul:
    print("\nColle cette valeur dans ADMIN_PASSWORD_HASH sur Render :\n")
    print(hash_genere)
else:
    from config import ADMIN_PASSWORD_HASH_FILE

    with open(ADMIN_PASSWORD_HASH_FILE, "w", encoding="utf-8") as f:
        f.write(hash_genere)
    print(f"Mot de passe admin enregistré dans {ADMIN_PASSWORD_HASH_FILE}")
