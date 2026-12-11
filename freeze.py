"""Export statique du portfolio pour Cloudflare.

Rend chaque page publique avec l'application Flask (contenu des projets lu
dans instance/portfolio.db), en français à la racine et en anglais sous /en/,
puis écrit le tout dans out/. Déploiement : ./deploy.sh

Le formulaire de contact (POST) et l'administration n'existent pas en
version statique : la page Contact renvoie vers LinkedIn.
"""
import os
import re
import shutil

from app import create_app
from app.models.projet import Projet

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGES = ["/", "/services", "/projets", "/a-propos", "/contact"]


def localiser(html: str, lang: str, page: str) -> str:
    """Remplace les liens de langue (session Flask) et préfixe /en en anglais."""
    fr_page = page
    en_page = "/en" + (page if page != "/" else "/")
    html = html.replace('href="/lang/fr"', f'href="{fr_page}"')
    html = html.replace('href="/lang/en"', f'href="{en_page}"')
    if lang == "en":
        def prefixe(m):
            url = m.group(2)
            if url.startswith(("/static/", "/en/", "/en\"")) or url == "/en":
                return m.group(0)
            if url.startswith("/") and not url.startswith("//"):
                # le lien FR du sélecteur de langue reste en français
                if m.group(0).endswith('>FR</a>'):
                    return m.group(0)
                return f'{m.group(1)}/en{url}{m.group(3)}'
            return m.group(0)
        html = re.sub(r'(href=")(/[^"]*)(")', prefixe, html)
        # le bouton FR doit pointer vers la page française
        html = re.sub(r'href="/en' + re.escape(fr_page) + r'"(\s+class="[^"]*">FR</a>)',
                      f'href="{fr_page}"' + r'\1', html)
    return html


def ecrire(chemin: str, html: str) -> None:
    dossier = os.path.join(OUT, chemin.strip("/"))
    os.makedirs(dossier, exist_ok=True)
    with open(os.path.join(dossier, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def main() -> None:
    app = create_app()
    app.config["STATIC_EXPORT"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(os.path.join(app.root_path, "static"), os.path.join(OUT, "static"))

    with app.app_context():
        pages = PAGES + [f"/projets/{p.slug}" for p in Projet.query.order_by(Projet.ordre)]

    client = app.test_client()
    for lang in ("fr", "en"):
        with client.session_transaction() as s:
            s["lang"] = lang
        for page in pages:
            r = client.get(page)
            assert r.status_code == 200, (lang, page, r.status_code)
            html = localiser(r.get_data(as_text=True), lang, page)
            ecrire(page if lang == "fr" else "/en" + page, html)
            print(f"{lang}  {page}")
    print(f"OK : {len(pages) * 2} pages dans out/")


if __name__ == "__main__":
    main()
