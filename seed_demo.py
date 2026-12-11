"""Pré-remplit la base avec les projets du portfolio. Idempotent : seuls les
projets dont le slug n'existe pas encore sont ajoutés, ce qui permet de
relancer le script après avoir ajouté un projet à la liste ci-dessous.

    python3 seed_demo.py
"""
from app import create_app
from app.extensions import db
from app.models.projet import Projet

PROJETS = [
    dict(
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
    ),
    dict(
        titre="Gestion École",
        slug="gestion-ecole",
        description_courte="Application de gestion scolaire pour établissements au Bénin.",
        description_longue=(
            "Plateforme SaaS multi-tenant : élèves, classes, présences, notes et "
            "bulletins (export PDF), paiements et impayés, comptabilité, emploi "
            "du temps, passage de classe et portail parents. Chaque école dispose "
            "de son espace isolé."
        ),
        description_courte_en="School management application for schools in Benin.",
        description_longue_en=(
            "Multi-tenant SaaS platform: students, classes, attendance, grades and "
            "report cards (PDF export), payments and arrears, accounting, "
            "timetables, class promotion and a parent portal. Each school gets "
            "its own isolated space."
        ),
        stack="Python, Flask, SQLAlchemy, PostgreSQL, ReportLab",
    ),
    dict(
        titre="XƆ̀ CE",
        slug="xo-ce",
        description_courte="PWA immobilière au Bénin : démarcheurs, propriétaires et locataires.",
        description_longue=(
            "Application de mise en relation immobilière : publication d'annonces, "
            "recherche sur carte, messagerie intégrée, vérification d'identité et "
            "notifications Web Push. Installable sur mobile (PWA)."
        ),
        description_courte_en="Real-estate PWA for Benin connecting agents, owners and tenants.",
        description_longue_en=(
            "Real-estate matching app: listings, map search, built-in messaging, "
            "identity verification and Web Push notifications. Installable on "
            "mobile (PWA)."
        ),
        stack="Next.js, TypeScript, Supabase, Leaflet, Tailwind CSS",
        lien_demo="https://logement-benin-app.onrender.com",
    ),
    dict(
        titre="Boussole",
        slug="boussole",
        description_courte="Plateforme e-learning avec coach de carrière IA et parcours par métier.",
        description_longue=(
            "Un coach d'orientation conversationnel basé sur l'IA et des parcours "
            "de formation par métier, pour aider les professionnels et jeunes "
            "diplômés d'Afrique francophone à démarrer ou évoluer dans leur "
            "carrière : cours, jalons, livrables, cohortes et certificats."
        ),
        description_courte_en="AI-powered e-learning platform with a career coach and job-based learning paths.",
        description_longue_en=(
            "A conversational AI career coach and job-based learning paths to help "
            "professionals and graduates in French-speaking Africa start or grow "
            "their careers: courses, milestones, deliverables, cohorts and "
            "certificates."
        ),
        stack="Next.js, TypeScript, Supabase, API Claude",
        lien_demo="https://boussole-5rn9.onrender.com",
    ),
    dict(
        titre="File d'attente",
        slug="file-attente",
        description_courte="Gestion de file d'attente et prise de rendez-vous pour guichets administratifs.",
        description_longue=(
            "Système conçu à partir d'un cahier des charges pour les "
            "administrations béninoises : prise de rendez-vous en ligne, "
            "vérification du dossier, appel des usagers à l'écran par guichet, "
            "notifications et tableau de bord. Extensible à d'autres "
            "administrations (mairies, CNSS, impôts...)."
        ),
        description_courte_en="Queue management and appointment booking for government service counters.",
        description_longue_en=(
            "System built from a formal specification for public administrations "
            "in Benin: online appointment booking, document checks, on-screen "
            "calling by counter, notifications and a dashboard. Extensible to "
            "other administrations."
        ),
        stack="Python, Flask, SQLAlchemy, PostgreSQL, Supabase Storage",
    ),
    dict(
        titre="Reservation System",
        slug="reservation-system",
        description_courte="Système distribué de réservation en microservices Spring Boot.",
        description_longue=(
            "Billetterie événementielle bâtie en microservices : verrouillage "
            "pessimiste PostgreSQL (validé à 100 utilisateurs simultanés sur un "
            "même siège), saga réservation + paiement avec compensations, "
            "transactional outbox, consommateurs idempotents, dead letter queues, "
            "authentification JWT et frontend Next.js."
        ),
        description_courte_en="Distributed booking system built with Spring Boot microservices.",
        description_longue_en=(
            "Event ticketing built as microservices: PostgreSQL pessimistic locking "
            "(validated with 100 concurrent users on one seat), booking + payment "
            "saga with compensations, transactional outbox, idempotent consumers, "
            "dead letter queues, JWT authentication and a Next.js frontend."
        ),
        stack="Java, Spring Boot, PostgreSQL, RabbitMQ, Docker, Next.js",
    ),
    dict(
        titre="CashPass",
        slug="cashpass",
        description_courte="Carte virtuelle internationale rechargeable par Mobile Money (MTN, Moov, C'Cash).",
        description_longue=(
            "Prototype bâti autour d'un wallet central : recharge Mobile Money en "
            "FCFA, conversion vers une carte virtuelle en USD, paiements "
            "marchands, codes promo, KYC, plafonds, rapprochement et webhooks."
        ),
        description_courte_en="International virtual card topped up via Mobile Money (MTN, Moov, C'Cash).",
        description_longue_en=(
            "Prototype built around a central wallet: Mobile Money top-ups in XOF, "
            "conversion to a USD virtual card, merchant payments, promo codes, "
            "KYC, limits, reconciliation and webhooks."
        ),
        stack="Python, Flask, SQLAlchemy",
    ),
    dict(
        titre="Idéation éditoriale",
        slug="ideation-editoriale",
        description_courte="Outil IA qui propose des sujets d'articles ancrés sur l'actualité.",
        description_longue=(
            "À partir des liens d'un ou plusieurs sites, l'outil analyse ce qui a "
            "déjà été publié, en déduit la ligne éditoriale, récupère l'actualité "
            "du moment sur ces thématiques puis propose des titres d'articles "
            "inédits qui citent leur source, regroupés par site."
        ),
        description_courte_en="AI tool that suggests article topics grounded in current news.",
        description_longue_en=(
            "From one or more website links, the tool analyses what has already "
            "been published, infers the editorial line, fetches current news on "
            "those topics and suggests fresh article titles citing their source, "
            "grouped by site."
        ),
        stack="Python, Flask, API Claude, SQLite",
    ),
    dict(
        titre="NexSoft",
        slug="nexsoft",
        description_courte="Site vitrine d'une agence de solutions digitales.",
        description_longue=(
            "Site de présentation des services de NexSoft (développement web et "
            "mobile, publicité en ligne, SEO, branding, maintenance), animé au "
            "scroll, sans backend : contact par e-mail, WhatsApp et formulaire."
        ),
        description_courte_en="Showcase website for a digital solutions agency.",
        description_longue_en=(
            "Showcase site for NexSoft's services (web and mobile development, "
            "online advertising, SEO, branding, maintenance) with scroll "
            "animations and no backend: contact by email, WhatsApp and a form."
        ),
        stack="Next.js, TypeScript, Tailwind CSS, Motion",
        lien_demo="https://nexsoft.monsitedeservices.workers.dev",
    ),
    dict(
        titre="House Prices (Kaggle)",
        slug="house-prices-kaggle",
        description_courte="Prédiction du prix des maisons : exercice de Machine Learning Kaggle.",
        description_longue=(
            "Régression sur 79 variables explicatives (maisons d'Ames, Iowa) : "
            "analyse exploratoire, feature engineering, traitement des outliers "
            "et de l'asymétrie, puis optimisation des hyperparamètres."
        ),
        description_courte_en="House price prediction: a Kaggle Machine Learning exercise.",
        description_longue_en=(
            "Regression on 79 explanatory variables (Ames, Iowa homes): "
            "exploratory analysis, feature engineering, outlier and skew "
            "handling, then hyperparameter tuning."
        ),
        stack="Python, pandas, scikit-learn, Jupyter",
        lien_repo="https://github.com/Vick-IA/house-prices-kaggle",
    ),
]

app = create_app()

with app.app_context():
    existants = {slug for (slug,) in db.session.query(Projet.slug)}
    nouveaux = [
        Projet(ordre=i, **p)
        for i, p in enumerate(PROJETS, start=1)
        if p["slug"] not in existants
    ]
    db.session.add_all(nouveaux)
    db.session.commit()
    print(f"{len(nouveaux)} projets ajoutés ({len(existants)} déjà présents).")
