"""
==========================================================
Arquivo: app/__init__.py

Criação e configuração da aplicação Flask.
==========================================================
"""

from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import db

from app.modules.products.routes import products_bp


def create_app() -> Flask:
    """
    Cria e configura a aplicação Flask.
    """

    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)

    app.register_blueprint(
        products_bp,
    )

    @app.get("/")
    def index():
        """
        Rota inicial da API.
        """
        return {
           "application": "Moderna ERP API",
            "status": "online",
            "message": "API funcionando corretamente.", 
        }

    @app.get("/api/health")
    def health_check():
        """
        Endpoint utilizado para verificar se a API
        está funcionando corretamente.
        """

        return {
            "application": "Moderna ERP API",
            "status": "online",
        }

    from app.modules.products.models import Product

    with app.app_context():
        db.create_all()

    return app