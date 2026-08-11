from flask import render_template, request, flash, redirect, url_for, session

from app.blueprints.main import bp
from app.blueprints.main.forms import ContactForm
from app.extensions import db
from app.models.projet import Projet
from app.models.message import Message
from app.translations import translate


@bp.route("/")
def index():
    projets_vedette = (
        Projet.query.filter_by(mis_en_avant=True).order_by(Projet.ordre).limit(3).all()
    )
    return render_template("main/index.html", projets=projets_vedette)


@bp.route("/services")
def services():
    return render_template("main/services.html")


@bp.route("/projets")
def projets():
    tous = Projet.query.order_by(Projet.ordre).all()
    return render_template("main/projets.html", projets=tous)


@bp.route("/projets/<slug>")
def projet_detail(slug):
    projet = Projet.query.filter_by(slug=slug).first_or_404()
    return render_template("main/projet_detail.html", projet=projet)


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
