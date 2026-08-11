"""Authentification admin minimaliste : un seul mot de passe, pas de table
utilisateur. Suffisant pour un portfolio à propriétaire unique.

En local, le hash est stocké dans instance/admin_password.txt, généré par
creer_mot_de_passe_admin.py (jamais commité, voir .gitignore). En
production (Render), le disque n'est pas persistant entre déploiements :
on lit alors le hash depuis la variable d'environnement ADMIN_PASSWORD_HASH
(générée une fois via creer_mot_de_passe_admin.py --hash-seul et collée
dans les settings Render), qui a priorité sur le fichier local.
"""
import os
from functools import wraps

from flask import current_app, session, redirect, url_for, flash
from werkzeug.security import check_password_hash


def verifier_mot_de_passe(mot_de_passe: str) -> bool:
    hash_stocke = os.environ.get("ADMIN_PASSWORD_HASH")
    if not hash_stocke:
        chemin = current_app.config["ADMIN_PASSWORD_HASH_FILE"]
        try:
            with open(chemin, "r", encoding="utf-8") as f:
                hash_stocke = f.read().strip()
        except FileNotFoundError:
            return False
    return bool(hash_stocke) and check_password_hash(hash_stocke, mot_de_passe)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_connecte"):
            flash("Connecte-toi pour accéder à l'administration.", "error")
            return redirect(url_for("admin.login"))
        return view(*args, **kwargs)

    return wrapped
