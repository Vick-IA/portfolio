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

    "footer.tagline": {"fr": "Cotonou, Bénin", "en": "Cotonou, Benin"},
    "footer.admin": {"fr": "Admin", "en": "Admin"},
}


def translate(key, lang):
    entry = STRINGS.get(key)
    if not entry:
        return key
    return entry.get(lang) or entry.get("fr") or key
