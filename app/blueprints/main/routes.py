from collections import Counter
from datetime import date

from flask import render_template, request, flash, redirect, url_for, session

from app.blueprints.main import bp
from app.blueprints.main.forms import ContactForm
from app.extensions import db
from app.models.projet import Projet
from app.models.message import Message
from app.translations import translate


def _technos(projet):
    return [t.strip() for t in (projet.stack or "").split(",") if t.strip()]


@bp.route("/")
def index():
    tous = Projet.query.order_by(Projet.ordre).all()
    projets_vedette = [p for p in tous if p.mis_en_avant][:6]
    stats = {
        "projets": len(tous),
        "en_ligne": sum(1 for p in tous if p.lien_demo),
        "technos": len({t.lower() for p in tous for t in _technos(p)}),
        "annees": date.today().year - 2021,
    }
    return render_template("main/index.html", projets=projets_vedette, galerie=tous, stats=stats)


@bp.route("/services")
def services():
    return render_template("main/services.html")


@bp.route("/projets")
def projets():
    tous = Projet.query.order_by(Projet.ordre).all()
    # Filtres : les technologies partagées par au moins deux projets.
    compte = Counter(t for p in tous for t in _technos(p))
    filtres = [t for t, n in compte.most_common() if n >= 2][:8]
    return render_template("main/projets.html", projets=tous, filtres=filtres)


@bp.route("/projets/<slug>")
def projet_detail(slug):
    projet = Projet.query.filter_by(slug=slug).first_or_404()
    tous = Projet.query.order_by(Projet.ordre).all()
    i = tous.index(projet)
    precedent = tous[i - 1] if i > 0 else None
    suivant = tous[i + 1] if i + 1 < len(tous) else None
    return render_template(
        "main/projet_detail.html",
        projet=projet, position=i, precedent=precedent, suivant=suivant,
    )


@bp.route("/a-propos")
def a_propos():
    return render_template("main/a_propos.html")


@bp.route("/contact", methods=["GET", "POST"])
def contact():
    lang = session.get("lang", "fr")
    form = ContactForm()
    if lang == "en":
        form.nom.label.text = "Name"
        form.email.label.text = "Email"
        form.contenu.label.text = "Message"

    if form.validate_on_submit():
        message = Message(
            nom=form.nom.data,
            email=form.email.data,
            contenu=form.contenu.data,
        )
        db.session.add(message)
        db.session.commit()
        flash(translate("contact.flash_success", lang), "success")
        return redirect(url_for("main.contact"))
    return render_template("main/contact.html", form=form)


@bp.route("/lang/<code>")
def set_lang(code):
    if code in ("fr", "en"):
        session["lang"] = code
    return redirect(request.referrer or url_for("main.index"))
