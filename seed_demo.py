"""Pré-remplit la base avec deux exemples de projets à titre de point de
départ — à modifier ou remplacer depuis l'administration ensuite.

    python3 seed_demo.py
"""
from app import create_app
from app.extensions import db
from app.models.projet import Projet

app = create_app()

with app.app_context():
    if Projet.query.count() > 0:
        print("Des projets existent déjà — aucun ajout.")
        raise SystemExit(0)

    exemples = [
        Projet(
            titre="SyCV",
            slug="sycv",
            description_courte="Application de tri et screening de CV, déployée en local.",
            description_longue=(
                "SyCV automatise le premier tri de candidatures : extraction du "
                "contenu des CV, scoring par rapport à une fiche de poste, et "
                "classement des candidats. Pensé pour tourner localement sans "
                "dépendance cloud (pas de Colab/ngrok)."
            ),
            description_courte_en="CV screening and ranking application, deployed locally.",
            description_longue_en=(
                "SyCV automates the first pass of candidate screening: extracting CV "
                "content, scoring against a job description, and ranking candidates. "
                "Built to run locally with no cloud dependency (no Colab/ngrok)."
            ),
            stack="Python, Flask, SQLite",
            lien_repo=None,
            ordre=1,
        ),
        Projet(
            titre="Gestion École",
            slug="gestion-ecole",
            description_courte="Application de gestion scolaire pour établissements au Bénin.",
            description_longue=(
                "Gestion des élèves, classes, présences, finances et bulletins "
                "(export PDF via ReportLab). Architecture multi-tenant, "
                "déployable sur Render avec base Postgres managée."
            ),
            description_courte_en="School management application for schools in Benin.",
            description_longue_en=(
                "Manages students, classes, attendance, finances and report cards "
                "(PDF export via ReportLab). Multi-tenant architecture, deployable on "
                "Render with a managed Postgres database."
            ),
            stack="Python, Flask, SQLAlchemy, ReportLab",
            lien_repo=None,
            ordre=2,
        ),
    ]

    db.session.add_all(exemples)
    db.session.commit()
    print(f"{len(exemples)} projets ajoutés.")
