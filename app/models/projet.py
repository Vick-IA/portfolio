from datetime import datetime

from app.extensions import db


class Projet(db.Model):
    """Un projet mis en avant dans le portfolio (étude de cas)."""

    __tablename__ = "projets"

    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(120), nullable=False)
    slug = db.Column(db.String(140), unique=True, nullable=False, index=True)
    description_courte = db.Column(db.String(280), nullable=False)
    description_longue = db.Column(db.Text, nullable=True)
    # Champs anglais optionnels : si vides, on retombe sur le texte français
    # (voir les méthodes *_loc ci-dessous). Le titre n'a pas d'équivalent EN
    # séparé — c'est généralement un nom propre (ex: "SyCV").
    description_courte_en = db.Column(db.String(280), nullable=True)
    description_longue_en = db.Column(db.Text, nullable=True)
    stack = db.Column(db.String(200), nullable=True)  # ex: "Flask, SQLite, ReportLab"
    image_url = db.Column(db.String(300), nullable=True)
    lien_demo = db.Column(db.String(300), nullable=True)
    lien_repo = db.Column(db.String(300), nullable=True)
    ordre = db.Column(db.Integer, default=0, nullable=False)  # tri d'affichage (croissant)
    mis_en_avant = db.Column(db.Boolean, default=True, nullable=False)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def description_courte_loc(self, lang):
        if lang == "en" and self.description_courte_en:
            return self.description_courte_en
        return self.description_courte

    def description_longue_loc(self, lang):
        if lang == "en" and self.description_longue_en:
            return self.description_longue_en
        return self.description_longue

    def __repr__(self):
        return f"<Projet {self.slug}>"
