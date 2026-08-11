from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField
from wtforms.validators import DataRequired, Email, Length

# Messages explicites en français (les messages par défaut de WTForms sont
# en anglais). Note : en mode EN, les labels changent dynamiquement dans la
# route mais ces messages de validation restent en français — cas limite
# rarement déclenché, pas jugé prioritaire de le rendre bilingue.
MSG_REQUIS = "Ce champ est requis."


class ContactForm(FlaskForm):
    nom = StringField("Nom", validators=[DataRequired(MSG_REQUIS), Length(max=120)])
    email = StringField(
        "Email",
        validators=[DataRequired(MSG_REQUIS), Email("Adresse email invalide."), Length(max=200)],
    )
    contenu = TextAreaField(
        "Message",
        validators=[DataRequired(MSG_REQUIS), Length(min=10, max=4000, message="Message trop court (10 caractères minimum).")],
    )
