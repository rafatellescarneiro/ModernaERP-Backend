from datetime import datetime

from app.extensions import db

class Product(db.Model):

    __tablename__ = "products"

    id = db.Column(
        db.String(36),
        primary_key=True,
    )

    codigo = db.Column(
        db.String(100),
        nullable=False,
        unique=True,
    )

    sku = db.Column(
        db.String(100),
        nullable=False,
        unique=True,
    )

    titulo = db.Column(
        db.String(255),
        nullable=False,
    )

    descricao = db.Column(
        db.Text,
        nullable=False,
        default=" ",
    )

    quantidade = db.Column(
        db.Integer,
        nullable=False,
        default= 0,
    )

    data_cadastro = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.now,
    )

    previsao_marketplace = db.Column(
        db.DateTime,
        nullable=True,
    )

    etapa = db.Column(
        db.String(50),
        nullable=False,
        default="ERP",
    )

    marketplaces = db.relationship(
        "ProductMarketplace",
        backref= "product",
        lazy= True,
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return(
            f"<Product "
            f"id={self.id} "
            f"codigo={self.codigo!r}>"
        )

