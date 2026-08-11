# Portfolio — installation locale

## Premier lancement

Double-clique sur `lancer_app.command` (ou depuis le terminal : `./lancer_app.command`).

Le script :
1. crée l'environnement virtuel `venv/` et installe les dépendances si besoin ;
2. initialise la base de données SQLite (`flask db upgrade`) ;
3. te demande de créer un mot de passe admin si aucun n'existe encore ;
4. démarre le serveur et ouvre `http://127.0.0.1:5002` dans le navigateur.

## Ajouter du contenu

- Va sur `http://127.0.0.1:5002/admin/login`, connecte-toi avec le mot de
  passe créé au premier lancement.
- Ajoute/modifie tes projets depuis l'interface d'administration.
- Ou lance `python3 seed_demo.py` pour pré-remplir avec deux exemples
  (SyCV, Gestion École) à titre de point de départ.

## Personnalisation rapide

- Nom et titre affichés : variables `SITE_NOM` / `SITE_TITRE` (voir `config.py`,
  surchargeables par variables d'environnement).
- Texte d'intro, section « À propos » : directement dans
  `app/templates/main/index.html` et `app/templates/main/a_propos.html`.
- Couleurs/style : Tailwind (CDN) — modifie les classes dans les templates,
  ou ajoute du CSS custom dans `app/static/css/style.css`.

## Changer le mot de passe admin

```
python3 creer_mot_de_passe_admin.py
```

## Déploiement sur Render

Voir `render.yaml` — connecte le repo GitHub à Render, il détecte le
`render.yaml` automatiquement (base Postgres + service web inclus).

Une seule étape manuelle : générer le hash du mot de passe admin et le
coller dans Render > Environment > `ADMIN_PASSWORD_HASH` (le disque de
Render n'est pas persistant, donc le fichier local `instance/admin_password.txt`
ne survivrait pas à un déploiement) :

```
python3 creer_mot_de_passe_admin.py --hash-seul
```
