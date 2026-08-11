"""Instances des extensions Flask, séparées pour éviter les imports circulaires."""
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()
