"""Chaînes de l'interface en français/anglais.

Approche volontairement simple (dictionnaire + session Flask) plutôt que
Flask-Babel : le volume de texte est faible et ça évite l'étape de
compilation des fichiers .po/.mo. Le contenu des projets (base de données)
est géré séparément via les colonnes `*_en` du modèle Projet.
"""

STRINGS = {
    "nav.home": {"fr": "Accueil", "en": "Home"},
    "nav.services": {"fr": "Services", "en": "Services"},
    "nav.projects": {"fr": "Projets", "en": "Projects"},
    "nav.about": {"fr": "À propos", "en": "About"},
    "nav.contact": {"fr": "Contact", "en": "Contact"},

    "site.titre": {"fr": "Développeur Web & Applications | Data & IA", "en": "Web & Application Developer | Data & AI"},

    "hero.badge": {"fr": "Ouvert aux opportunités · Cotonou, Bénin", "en": "Open to work · Cotonou, Benin"},
    "hero.intro": {
        "fr": "Basé à Cotonou, je conçois des applications web et des solutions d'IA appliquées à des besoins concrets — de la rédaction et du développement WordPress à des applications Python/Flask intégrant machine learning et analyse de données.",
        "en": "Based in Cotonou, I design web applications and AI solutions for real-world needs — from content writing and WordPress development to Python/Flask applications with machine learning and data analysis.",
    },
    "hero.cta_projects": {"fr": "Voir mes projets", "en": "View my work"},
    "hero.cta_contact": {"fr": "Me contacter", "en": "Get in touch"},

    "skill.genai": {"fr": "IA générative", "en": "Generative AI"},

    "section.projects_recent": {"fr": "Projets récents", "en": "Recent projects"},
    "section.portfolio": {"fr": "Portfolio", "en": "Portfolio"},
    "section.parcours": {"fr": "Parcours", "en": "Background"},
    "section.services": {"fr": "Services", "en": "Services"},

    "projects.title": {"fr": "Projets", "en": "Projects"},
    "projects.empty_pre": {"fr": "Aucun projet pour l'instant — ajoute-en depuis", "en": "No projects yet — add one from"},
    "projects.empty_link": {"fr": "l'administration", "en": "the admin panel"},

    "project_detail.back": {"fr": "Tous les projets", "en": "All projects"},
    "project_detail.demo": {"fr": "Voir la démo", "en": "View demo"},
    "project_detail.code": {"fr": "Code source", "en": "Source code"},

    "about.title": {"fr": "À propos", "en": "About"},
    "about.bio_p1": {
        "fr": "Rédacteur web et développeur WordPress depuis 2021, j'ai accompagné des agences (SINAPI, Feed Red Agency) et des clients en freelance sur la production de contenu, le SEO et le développement de sites WordPress — avec, ces dernières années, une intégration croissante de l'IA générative dans ces workflows.",
        "en": "A web content writer and WordPress developer since 2021, I've worked with agencies (SINAPI, Feed Red Agency) and freelance clients on content production, SEO, and WordPress development — with a growing integration of generative AI into these workflows over the past few years.",
    },
    "about.bio_p2": {
        "fr": "Cette évolution m'a naturellement mené vers un Master en Big Data & Intelligence Artificielle à Pigier Bénin (2024-2026), après une Licence en informatique appliquée à la gestion des entreprises (UPI-ONM). Je développe aujourd'hui des applications Python/Flask qui allient développement web classique et modélisation prédictive — comme les projets présentés sur ce site.",
        "en": "That evolution naturally led me to a Master's in Big Data & Artificial Intelligence at Pigier Bénin (2024-2026), after a Bachelor's in business computing (UPI-ONM). I now build Python/Flask applications that combine classic web development with predictive modeling — like the projects featured on this site.",
    },
    "about.skills": {"fr": "Compétences", "en": "Skills"},
    "about.education": {"fr": "Formation", "en": "Education"},
    "about.edu1_title": {"fr": "Master, Intelligence Artificielle & Big Data", "en": "Master's, Artificial Intelligence & Big Data"},
    "about.edu1_meta": {"fr": "Pigier Bénin · 2024–2026", "en": "Pigier Bénin · 2024–2026"},
    "about.edu2_title": {"fr": "Licence, Informatique appliquée à la gestion des entreprises", "en": "Bachelor's, Business Computing"},
    "about.edu2_meta": {"fr": "UPI-ONM · 2021–2024", "en": "UPI-ONM · 2021–2024"},

    "contact.title": {"fr": "Discutons", "en": "Let's talk"},
    "contact.subtitle": {"fr": "Une idée de projet, une opportunité ? Écris-moi.", "en": "A project idea, an opportunity? Reach out."},
    "contact.name": {"fr": "Nom", "en": "Name"},
    "contact.email": {"fr": "Email", "en": "Email"},
    "contact.message": {"fr": "Message", "en": "Message"},
    "contact.send": {"fr": "Envoyer", "en": "Send"},
    "contact.flash_success": {"fr": "Merci, ton message a bien été envoyé !", "en": "Thanks, your message has been sent!"},

    "services.eyebrow": {"fr": "Ce que je propose", "en": "What I offer"},
    "services.title": {"fr": "Services", "en": "Services"},
    "services.subtitle": {
        "fr": "Des prestations concrètes pour des besoins web, contenu et data — du site vitrine à l'application sur mesure.",
        "en": "Practical services for web, content and data needs — from showcase sites to custom applications.",
    },
    "services.web_title": {"fr": "Développement web sur mesure", "en": "Custom web development"},
    "services.web_desc": {
        "fr": "Sites WordPress et applications Python/Flask, de la conception à la mise en ligne : vitrines, outils métier, tableaux de bord.",
        "en": "WordPress sites and Python/Flask applications, from design to launch: showcase sites, business tools, dashboards.",
    },
    "services.ai_title": {"fr": "IA & analyse de données appliquée", "en": "Applied AI & data analysis"},
    "services.ai_desc": {
        "fr": "Automatisation, scoring, modèles prédictifs avec Python (Pandas, Scikit-learn) branchés sur des besoins métier réels.",
        "en": "Automation, scoring, predictive models with Python (Pandas, Scikit-learn) connected to real business needs.",
    },
    "services.content_title": {"fr": "Contenu & SEO", "en": "Content & SEO"},
    "services.content_desc": {
        "fr": "Rédaction web optimisée, stratégie de contenu et intégration de l'IA générative dans vos workflows éditoriaux.",
        "en": "SEO-optimized web writing, content strategy, and generative AI integration into your editorial workflows.",
    },
    "services.cta_title": {"fr": "Un projet en tête ?", "en": "Have a project in mind?"},
    "services.cta_subtitle": {"fr": "Discutons de vos besoins et de la meilleure façon de vous aider.", "en": "Let's talk about your needs and how I can help."},
    "services.cta_button": {"fr": "Demander un devis", "en": "Request a quote"},

    # --- Refonte : accueil -------------------------------------------------
    "hero.hello": {"fr": "Salut, moi c'est", "en": "Hi, I'm"},
    "hero.headline_pre": {"fr": "Je conçois des", "en": "I build"},
    "hero.words": {
        "fr": "applications web|solutions d'IA|plateformes SaaS|outils data",
        "en": "web applications|AI solutions|SaaS platforms|data tools",
    },
    "hero.headline_post": {"fr": "qui servent de vrais besoins.", "en": "that solve real problems."},
    "hero.scroll": {"fr": "Défiler", "en": "Scroll"},
    "stats.projects": {"fr": "Projets réalisés", "en": "Projects built"},
    "stats.years": {"fr": "Années d'expérience", "en": "Years of experience"},
    "stats.live": {"fr": "Applications en ligne", "en": "Live applications"},
    "stats.stacks": {"fr": "Technologies utilisées", "en": "Technologies used"},
    "home.featured_eyebrow": {"fr": "Réalisations", "en": "Selected work"},
    "home.featured_title": {"fr": "Des produits complets, de l'idée à la mise en ligne.", "en": "Complete products, from idea to launch."},
    "home.all_projects": {"fr": "Tous les projets", "en": "All projects"},
    "home.services_eyebrow": {"fr": "Services", "en": "Services"},
    "home.services_title": {"fr": "Ce que je peux faire pour vous", "en": "How I can help"},
    "home.process_eyebrow": {"fr": "Méthode", "en": "Process"},
    "home.process_title": {"fr": "Comment je travaille", "en": "How I work"},
    "process.1_t": {"fr": "Écouter", "en": "Listen"},
    "process.1_d": {"fr": "On clarifie ensemble le besoin, les utilisateurs et les objectifs.", "en": "We clarify the need, the users and the goals together."},
    "process.2_t": {"fr": "Concevoir", "en": "Design"},
    "process.2_d": {"fr": "Parcours, maquettes et architecture technique adaptés au contexte.", "en": "User flows, mockups and a technical architecture that fits the context."},
    "process.3_t": {"fr": "Développer", "en": "Build"},
    "process.3_d": {"fr": "Des livraisons régulières et testées, que vous voyez avancer.", "en": "Regular, tested deliveries you can watch progress."},
    "process.4_t": {"fr": "Lancer & suivre", "en": "Launch & support"},
    "process.4_d": {"fr": "Mise en ligne, prise en main et améliorations continues.", "en": "Go-live, onboarding and continuous improvements."},
    "cta.title": {"fr": "Un projet en tête ? Construisons-le ensemble.", "en": "Got a project in mind? Let's build it together."},
    "cta.subtitle": {"fr": "Site, application métier, outil IA : parlons de ce dont vous avez besoin.", "en": "Website, business app, AI tool: let's talk about what you need."},
    "cta.button": {"fr": "Démarrer un projet", "en": "Start a project"},
    "common.view": {"fr": "Voir le projet", "en": "View project"},
    "common.live": {"fr": "En ligne", "en": "Live"},

    # --- Refonte : projets ---------------------------------------------------
    "projects.subtitle": {
        "fr": "Applications web, plateformes SaaS, outils d'IA et de data : chacun pensé pour un besoin réel.",
        "en": "Web apps, SaaS platforms, AI and data tools: each built for a real need.",
    },
    "projects.filter_all": {"fr": "Tous", "en": "All"},
    "projects.count": {"fr": "projets", "en": "projects"},
    "projects.none": {"fr": "Aucun projet avec cette technologie.", "en": "No project with this technology."},
    "project_detail.overview": {"fr": "Aperçu", "en": "Overview"},
    "project_detail.stack": {"fr": "Technologies", "en": "Tech stack"},
    "project_detail.links": {"fr": "Liens", "en": "Links"},
    "project_detail.private": {"fr": "Code source privé, présentation sur demande.", "en": "Private source code, walkthrough on request."},
    "project_detail.prev": {"fr": "Projet précédent", "en": "Previous project"},
    "project_detail.next": {"fr": "Projet suivant", "en": "Next project"},

    # --- Refonte : à propos / contact / services -----------------------------
    "about.eyebrow": {"fr": "Qui suis-je", "en": "Who I am"},
    "about.headline": {"fr": "Du contenu au code, de la donnée à l'IA.", "en": "From content to code, from data to AI."},
    "about.fact_location": {"fr": "Localisation", "en": "Location"},
    "about.fact_focus": {"fr": "Spécialités", "en": "Focus"},
    "about.fact_focus_v": {"fr": "Web · Data · IA", "en": "Web · Data · AI"},
    "about.fact_languages": {"fr": "Langues", "en": "Languages"},
    "about.fact_languages_v": {"fr": "Français, anglais", "en": "French, English"},
    "about.group_web": {"fr": "Développement web", "en": "Web development"},
    "about.group_data": {"fr": "Data & IA", "en": "Data & AI"},
    "about.group_content": {"fr": "Contenu & outils", "en": "Content & tools"},
    "contact.eyebrow": {"fr": "Contact", "en": "Contact"},
    "contact.side_title": {"fr": "Parlons de votre projet", "en": "Let's talk about your project"},
    "contact.side_text": {
        "fr": "Décrivez votre besoin en quelques lignes : je reviens vers vous avec des questions ou une première proposition.",
        "en": "Describe your need in a few lines: I'll get back to you with questions or a first proposal.",
    },
    "contact.static_title": {"fr": "Écrivez-moi sur LinkedIn", "en": "Message me on LinkedIn"},
    "contact.static_text": {
        "fr": "Le moyen le plus rapide de me joindre : envoyez-moi un message sur LinkedIn avec quelques mots sur votre projet ou votre opportunité. Je réponds en français ou en anglais.",
        "en": "The fastest way to reach me: send me a LinkedIn message with a few words about your project or opportunity. I reply in French or English.",
    },
    "contact.static_cta": {"fr": "Me contacter sur LinkedIn", "en": "Contact me on LinkedIn"},
    "contact.languages": {"fr": "Échanges en français ou en anglais", "en": "Conversations in French or English"},
    "services.process_title": {"fr": "Une méthode simple et transparente", "en": "A simple, transparent process"},
    "footer.cta": {"fr": "Travaillons ensemble", "en": "Let's work together"},
    "footer.cta_sub": {"fr": "Une idée, une question, une opportunité ? Écrivez-moi.", "en": "An idea, a question, an opportunity? Drop me a line."},
    "footer.nav": {"fr": "Navigation", "en": "Navigation"},
    "footer.elsewhere": {"fr": "Ailleurs", "en": "Elsewhere"},
    "footer.top": {"fr": "Haut de page", "en": "Back to top"},

    # --- Couche d'animation avancée -------------------------------------------
    "fx.loading": {"fr": "Chargement de l'expérience", "en": "Loading the experience"},
    "fx.view": {"fr": "Voir", "en": "View"},
    "fx.drag": {"fr": "Faites défiler", "en": "Keep scrolling"},
    "manifesto.eyebrow": {"fr": "Manifeste", "en": "Manifesto"},
    "manifesto.text": {
        "fr": "Vos idées. Mon code. Des produits qui marchent.",
        "en": "Your ideas. My code. Products that work.",
    },
    "giant.band": {"fr": "Web · Data · IA · Produits · ", "en": "Web · Data · AI · Products · "},

    "footer.tagline": {"fr": "Cotonou, Bénin", "en": "Cotonou, Benin"},
    "footer.admin": {"fr": "Admin", "en": "Admin"},
}


def translate(key, lang):
    entry = STRINGS.get(key)
    if not entry:
        return key
    return entry.get(lang) or entry.get("fr") or key
