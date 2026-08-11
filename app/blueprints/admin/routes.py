from flask import render_template, redirect, url_for, flash, session, request

from app.blueprints.admin import bp
from app.blueprints.admin.auth import verifier_mot_de_passe, login_required
from app.blueprints.admin.forms import LoginForm, ProjetForm
from app.extensions import db
from app.models.projet import Projet
from app.models.message import Message


@bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        if verifier_mot_de_passe(form.mot_de_passe.data):
            session["admin_connecte"] = True
            return redirect(url_for("admin.projets"))
        flash("Mot de passe incorrect.", "error")
    return render_template("admin/login.html", form=form)


@bp.route("/logout")
def logout():
    session.pop("admin_connecte", None)
    return redirect(url_for("main.index"))


@bp.route("/")
@login_required
def projets():
    tous = Projet.query.order_by(Projet.ordre).all()
    return render_template("admin/projets.html", projets=tous)


@bp.route("/projets/nouveau", methods=["GET", "POST"])
@login_required
def projet_nouveau():
    form = ProjetForm()
    if form.validate_on_submit():
        projet = Projet()
        form.populate_obj(projet)
        db.session.add(projet)
        db.session.commit()
        flash("Projet créé.", "success")
        return redirect(url_for("admin.projets"))
    return render_template("admin/projet_form.html", form=form, projet=None)


@bp.route("/projets/<int:projet_id>/modifier", methods=["GET", "POST"])
@login_required
def projet_modifier(projet_id):
    projet = Projet.query.get_or_404(projet_id)
    form = ProjetForm(obj=projet)
    if form.validate_on_submit():
        form.populate_obj(projet)
        db.session.commit()
        flash("Projet mis à jour.", "success")
        return redirect(url_for("admin.projets"))
    return render_template("admin/projet_form.html", form=form, projet=projet)


@bp.route("/projets/<int:projet_id>/supprimer", methods=["POST"])
@login_required
def projet_supprimer(projet_id):
    projet = Projet.query.get_or_404(projet_id)
    db.session.delete(projet)
    db.session.commit()
    flash("Projet supprimé.", "success")
    return redirect(url_for("admin.projets"))


@bp.route("/messages")
@login_required
def messages():
    tous = Message.query.order_by(Message.date_envoi.desc()).all()
    return render_template("admin/messages.html", messages=tous)
