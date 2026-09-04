from ..models import Marketplace
from ..repositories.marketplace_repository import (
    MarketplaceRepository,
)

class MarketplaceService:

    def __init__(
        self,
        repository: MarketplaceRepository
    ):
        self.repository = repository

    def get_all(
        self,
    ) -> list[Marketplace]:

        return self.repository.find_all()

    def create(
        self,
        nome: str,
    ) -> Marketplace:

        normalized_name = nome.strip()

        if not normalized_name:
            raise ValueError(
                "O nome do marketplace é obrigatório."
            )

        existing_marketplace = (
            self.repository.find_by_name(
                normalized_name,
            )
        )

        if existing_marketplace:
            raise ValueError(
                "Marketplace já cadastrado."
            )

        marketplace = Marketplace(
            nome=normalized_name,
            ativo= True,
        )

        return self.repository.save(
            marketplace,
        )

    def get_by_id(
        self,
        marketplace_id: int,
    ) -> Marketplace:
        marketplace = (
            self.repository.find_by_id(
                marketplace_id,
            )
        )

        if marketplace is None:
            raise ValueError(
                "Marketplace não encontrado"
            )

        return marketplace
    
    def update(
        self,
        marketplace_id: int,
        nome: str,
    ) -> Marketplace:
        marketplace = self.get_by_id(
            marketplace_id,
        )

        normalized_name = nome.strip()

        if not normalized_name:
            raise ValueError(
                "O nome do marketplace é obrigatório."
            )

        existing_marketplace = (
            self.repository.find_by_name(
                normalized_name,
            )
        )

        if(
            existing_marketplace
            and existing_marketplace.id
            != marketplace.id
        ): 
            raise ValueError(
                "Marketplace já cadastrado."
            )

        marketplace.nome = (
            normalized_name
        )

        return self.repository.update(
            marketplace,
        )

    def update_active(
        self,
        marketplace_id: int,
        ativo: bool,
    ) -> Marketplace:
        marketplace = self.get_by_id(
            marketplace_id,
        )

        marketplace.ativo = ativo

        return self.repository.update(
            marketplace,
        )
    