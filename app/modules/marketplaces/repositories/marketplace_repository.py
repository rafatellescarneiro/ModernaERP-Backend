from app.extensions import db

from ..models import Marketplace


class MarketplaceRepository:

    def find_all(
        self,
    ) -> list[Marketplace]:

        marketplaces = (
            Marketplace.query
            .order_by(Marketplace.nome.asc(),
            )
            .all()
        )

        print(
            "MARKETPLACES NO BANCO:",
            marketplaces,
        )

        return marketplaces 

    def find_by_name(
        self,
        nome: str,
    ) -> Marketplace | None:

        return (
            Marketplace.query
            .filter(
                db.func.lower(Marketplace.nome)
                == nome.lower()
            )
            .first()
        )

    def save(
        self,
        marketplace: Marketplace,
    ) -> Marketplace:

        db.session.add(marketplace)
        db.session.commit()

        return marketplace

    def find_by_id(
        self,
        marketplace_id: int,
    ) -> Marketplace | None:
        return db.session.get(
            Marketplace,
            marketplace_id,
        )

    def update(
        self,
        marketplace: Marketplace,
    ) -> Maretplace: 
        db.session.commit()

        return marketplace