from typing import Optional

from app.extensions import db
from app.modules.products.models import Product


class ProductRepository:

    def find_all(self) -> list[Product]:

        return Product.query.all()

    def find_by_id(
        self,
        product_id: str,
    ) -> Optional[Product]:

        return db.session.get(
            Product,

            product_id,
        )

    def find_by_codigo(
        self,
        codigo: str,
    ) -> Optional[Product]:

        return Product.query.filter_by(
            codigo=codigo,
        ).first()

    def find_by_sku(
        self,
        sku: str,
    ) -> Optional[Product]:

        return Product.query.filter_by(
            sku=sku,
        ).first()

    def search(
        self,
        term: str,
    ) -> list[Product]:


        search_term = f"%{term}%"

        return (
            Product.query
            .filter(
                db.or_(
                    Product.codigo.ilike(search_term),
                    Product.sku.ilike(search_term),
                )
            )
            .all()
        )

    def save(
        self,
        product: Product,
    ) -> Product:

        db.session.add(product)
        db.session.commit()

        return product

    def update(
        self,
        product: Product,
    ) -> Product:

        db.session.commit()

        return product

    def delete(
        self,
        product: Product,
    ) -> None: 

        db.session.delete(product)
        db.session.commit()

    