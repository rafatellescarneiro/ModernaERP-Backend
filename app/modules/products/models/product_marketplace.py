from app.extensions import db

class ProductMarketplace(db.Model):
    __tablename__ = "product_marketplaces"

    id = db.Column(
        db.Integer,
        primary_key= True,
    )

    product_id = db.Column(
        db.String,
        db.ForeignKey("products.id"),
        nullable=False
    )

    marketplace_id = db.Column(
        db.Integer,
        db.ForeignKey("marketplaces.id"),
        nullable=False
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="NOT_SENT",
    )
