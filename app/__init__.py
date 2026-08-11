"""Application factory."""
from flask import Flask, session

from config import Config
from app.extensions import db, migrate
from app.translations import translate


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app.blueprints.main import bp as main_bp
    from app.blueprints.admin import bp as admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    with app.app_context():
        from app.models import projet, message  # noqa: F401 — enregistre les modèles

    @app.context_processor
    def inject_i18n():
        current_lang = session.get("lang", "fr")
        return dict(t=lambda key: translate(key, current_lang), lang=current_lang)

    return app
