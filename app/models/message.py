from datetime import datetime

from app.extensions import db


class Message(db.Model):
    """Message reçu via le formulaire de contact."""

    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(200), nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    lu = db.Column(db.Boolean, default=False, nullable=False)
    date_envoi = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<Message de {self.nom}>"
