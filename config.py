"""Configuration de l'application.

Base de données : SQLite dans instance/, en local comme sur Render (pas de
Postgres séparé — voir render.yaml pour le contexte). Si DATABASE_URL est
défini un jour (ex: ajout d'un Postgres managé), on bascule dessus
automatiquement.
"""
import os
import secrets

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
os.makedirs(INSTANCE_DIR, exist_ok=True)

SECRET_KEY_FILE = os.path.join(INSTANCE_DIR, "secret_key.txt")
ADMIN_PASSWORD_HASH_FILE = os.path.join(INSTANCE_DIR, "admin_password.txt")


def _load_or_create_secret_key() -> str:
    env_key = os.environ.get("SECRET_KEY")
    if env_key:
        return env_key
    if os.path.exists(SECRET_KEY_FILE):
        with open(SECRET_KEY_FILE, "r", encoding="utf-8") as f:
            key = f.read().strip()
            if key:
                return key
    key = secrets.token_hex(32)
    with open(SECRET_KEY_FILE, "w", encoding="utf-8") as f:
        f.write(key)
    return key


def _database_uri() -> str:
    url = os.environ.get("DATABASE_URL")
    if not url:
        return "sqlite:///" + os.path.join(INSTANCE_DIR, "portfolio.db")
    # On utilise le driver psycopg (v3), plus fiable à installer (wheels
    # disponibles pour les versions récentes de Python). Certains
    # fournisseurs (héritage Heroku) donnent "postgres://" ou
    # "postgresql://" (dialecte psycopg2 par défaut) : on force le
    # dialecte psycopg dans les deux cas.
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


# Render définit automatiquement RENDER=true sur ses services — on s'en sert
# pour distinguer prod/local plutôt que de dépendre de DATABASE_URL (qui
# n'est plus utilisé ici en l'absence de Postgres séparé).
EN_PRODUCTION = os.environ.get("RENDER") == "true"


class Config:
    SECRET_KEY = _load_or_create_secret_key()
    SQLALCHEMY_DATABASE_URI = _database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True} if EN_PRODUCTION else {}
    INSTANCE_DIR = INSTANCE_DIR
    ADMIN_PASSWORD_HASH_FILE = ADMIN_PASSWORD_HASH_FILE
    SESSION_COOKIE_SECURE = EN_PRODUCTION
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    # Nom et sous-titre affichés dans le layout — à personnaliser.
    STATIC_EXPORT = False
    SITE_NOM = os.environ.get("SITE_NOM", "Victorin Allagbe")
    SITE_TITRE = os.environ.get(
        "SITE_TITRE", "Développeur Web & Applications | Data & IA"
    )
