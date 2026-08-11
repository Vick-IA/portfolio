from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, BooleanField, PasswordField
from wtforms.validators import DataRequired, Length, Optional, URL


class LoginForm(FlaskForm):
    mot_de_passe = PasswordField("Mot de passe", validators=[DataRequired()])


class ProjetForm(FlaskForm):
    titre = StringField("Titre", validators=[DataRequired(), Length(max=120)])
    slug = StringField(
        "Slug (URL)", validators=[DataRequired(), Length(max=140)],
        description="ex: sycv-screening-cv",
    )
    description_courte = StringField(
        "Description courte", validators=[DataRequired(), Length(max=280)]
    )
    description_longue = TextAreaField("Description longue (étude de cas)", validators=[Optional()])
    description_courte_en = StringField(
        "Description courte (EN)", validators=[Optional(), Length(max=280)],
        description="Optionnel — si vide, la version française s'affiche aussi en anglais.",
    )
    description_longue_en = TextAreaField("Description longue (EN)", validators=[Optional()])
    stack = StringField("Stack technique", validators=[Optional(), Length(max=200)])
    image_url = StringField("URL image", validators=[Optional(), Length(max=300)])
    lien_demo = StringField("Lien démo", validators=[Optional(), URL(), Length(max=300)])
    lien_repo = StringField("Lien dépôt (GitHub)", validators=[Optional(), URL(), Length(max=300)])
    ordre = IntegerField("Ordre d'affichage", default=0)
    mis_en_avant = BooleanField("Mis en avant sur l'accueil", default=True)
