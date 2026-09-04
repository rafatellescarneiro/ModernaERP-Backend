from app.extensions import db

class Marketplace(db.Model):

    __tablename__ = "marketplaces"

    id = db.Column(
        db.Integer,
        primary_key=True,
    )

    nome = db.Column(
        db.String(100),
        nullable= False,
        unique= True,
    )

    ativo = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
    )

    product_marketplaces = db.relationship(
        "ProductMarketplace",
        backref="marketplace_data",
        lazy=True,
    )