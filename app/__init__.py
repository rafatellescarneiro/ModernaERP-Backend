"""
==========================================================
Arquivo: app/__init__.py

Criação e configuração da aplicação Flask.
==========================================================
"""

from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import (
    db,
    migrate
)

from app.modules.products.routes import products_bp
from app.modules.marketplaces.routes import marketplaces_bp

from app.modules.products.models import Product
from app.modules.products.models.product_marketplace import ProductMarketplace
from app.modules.marketplaces.models import Marketplace

def create_app() -> Flask:
    """
    Cria e configura a aplicação Flask.
    """

    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(
        app,
            resources={
                r"/api/*": {
                    "origins": [
                        "http://localhost:5173",
                        "http://127.0.0.1:5173",
                    ],
                    "methods": [
                        "GET",
                        "POST",
                        "PUT",
                        "PATCH",
                        "DELETE",
                        "OPTIONS",
                    ],
                    "allow_headers": [
                        "Content-Type",
                    ],
                }
            },
    )

    db.init_app(app)

    migrate.init_app(
        app,
        db,
    )

    app.register_blueprint(
        products_bp,
    )

    app.register_blueprint(
        marketplaces_bp,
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

    

    with app.app_context():
        db.create_all()

    return app