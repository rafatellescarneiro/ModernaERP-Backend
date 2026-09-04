from typing import Optional

from app.modules.products.models import Product
from app.modules.products.repositories import ProductRepository
from app.modules.products.models.product_marketplace import (
    ProductMarketplace,
)
from app.modules.marketplaces.repositories import MarketplaceRepository

class ProductService:
    """
    Camada responsável pelas regras de negócio
    relacionadas aos produtos.
    """

    def __init__(
        self,
        repository: ProductRepository,
    ) -> None:

        self.repository = repository


    def get_all(self) -> list[Product]:
        """
        Retorna todos os produtos.
        """

        return self.repository.find_all()


    def get_by_id(
        self,
        product_id: str,
    ) -> Optional[Product]:
        """
        Busca um produto pelo ID.
        """

        return self.repository.find_by_id(
            product_id,
        )


    def find_by_codigo(
        self,
        codigo: str,
    ) -> Optional[Product]:
        """
        Busca um produto pelo código.
        """

        normalized_codigo = codigo.strip()

        if not normalized_codigo:
            return None
        
        return self.repository.find_by_codigo(
            normalized_codigo,
        )


    def find_by_sku(
        self,
        sku: str,
    ) -> Optional[Product]:
        """
        Busca um produto pelo SKU.
        """

        normalized_sku = sku.strip()

        if not normalized_sku:
            return None

        return self.repository.find_by_sku(
            normalized_sku,
        )


    def search(
            self,
            term: str,
        ) -> list[Product]:
    
            normalized_term = term.strip()

            if not normalized_term:
                return self.repository.find_all()

            return self.repository.search(
                normalized_term,
            )


    def create(
        self,
        product: Product,
    ) -> Product: 
        """
        Cria um novo produto.
        """

        existing_codigo = (
            self.repository.find_by_codigo(
                product.codigo,
            )
        )

        if existing_codigo is not None:
            raise ValueError(
                "Já existe um produto com este código."
            )

        existing_sku = (
            self.repository.find_by_sku(
                product.sku,
            )
        )

        if existing_sku is not None:
            raise ValueError(
                "Já existe um produto com este SKU."
            )
        

        return self.repository.save(
            product,
        )


    def update(
        self,
        product: Product,
    ) -> Product:
        """
        Atualiza um produto existente.
        """

        existing_product = (
            self.repository.find_by_id(
                product.id,
            )
        )

        if existing_product is None:
            raise ValueError(
                "Produto não encontrado."
            )

        codigo_product = (
            self.repository.find_by_codigo(
                product.codigo,
            )
        )

        if(
            codigo_product is not None
            and codigo_product.id != product.id
        ):
            raise ValueError(
                "Já existe outro produto com este código."
            )

        sku_product = (
            self.repository.find_by_sku(
                product.sku,
            )
        )

        if(
            sku_product is not None
            and sku_product.id != product.id
        ):
            raise ValueError(
                "Já existe outro produto com este SKU."
            )

        return self.repository.update(
            product,
        )

    def update_step(
        self,
        product_id: str,
        step: str,
    ) -> Product:

        product = self.repository.find_by_id(
            product_id,
        )

        if product is None:
            raise ValueError(
                "Produto não encontrado."
            )

        allowed_steps = {
            "ERP",
            "DESCRIPTION",
            "IMAGES",
            "PRECODE",
            "MARKETPLACE",
            "FINISHED",
        }

        if step not in allowed_steps:
            raise ValueError(
                "Etapa inválida."
            )

        product.etapa = step

        return self.repository.update(
            product,
        )
    

    def delete(
        self,
        product_id: str,
    ) -> None:
        """
        Exclui um produto.
        """

        product = (
            self.repository.find_by_id(
                product_id,
            )
        )

        if product is None: 
            raise ValueError(
                "Produto não encontrado."
            )

        self.repository.delete(
            product,
        )

    def add_marketplace(
        self,
        product_id: str,
        marketplace_id: int,
    )-> Product:
        
        product = self.repository.find_by_id(
            product_id,
        )

        if product is None:
            raise ValueError(
                "Produto não encontrado."
            )

        marketplace_repository = (
            MarketplaceRepository()
        )

        marketplace_data = (
            marketplace_repository.find_by_id(
                marketplace_id,
            )
        )

        if marketplace_data is None:
            raise ValueError(
                "Marketplace não encontrado."
            )

        if not marketplace_data.ativo:
            raise ValueError(
                "Marketplace está inativo."
            )
        
        existing_marketplace = next(
            (
                product_marketplace
                for product_marketplace 
                in product.marketplaces
                if product_marketplace.marketplace_id
                == marketplace_id
            ),
            None,
        )

        if existing_marketplace:
            raise ValueError(
                "Marketplace já cadastrado para este produto."
            )

        product_marketplace = ProductMarketplace(
            marketplace_id=marketplace_data.id,
            status="NOT_SENT",
        )

        product.marketplaces.append(
            product_marketplace,
        )

        return self.repository.update(
            product,
        )

    def update_marketplace_status(
        self,
        produtc_id: str,
        marketplace_id: int,
        status: str,
    ) -> Product:
        product = self.repository.find_by_id(
            produtc_id,
        )

        if product is None:
            raise ValueError(
                "Produto não encontrado."
            )

        allowed_statuses = {
            "NOT_SENT",
            "PROCESSING",
            "SENT",
            "ERROR",
        }

        if status not in allowed_statuses:
            raise ValueError(
                "Status de marketplace inválido."
            )

        marketplace = next(
            (
                marketplace
                for marketplace
                in product.marketplaces
                if marketplace.id
                == marketplace_id
            ),
            None,
        )

        if marketplace is None:
            raise ValueError(
                "Marketplace não encontrado."
            )
            
        marketplace.status = status

        return self.repository.update(
            product,
        )

    def delete_marketplace(
        self,
        product_id: str,
        marketplace_id: int,
    ) -> Product:
        product = self.repository.find_by_id(
            product_id,
        )

        if product is None:
            raise ValueError(
                "Produto não encontrado."
            )

        marketplace = next(
            (
                marketplace
                for marketplace
                in product.marketplaces
                if marketplace.id
                == marketplace_id
            ),
            None,
        )

        if marketplace is None:
            raise ValueError(
                "Marketplace não encotrado."
            )

        product.marketplaces.remove(
            marketplace,
        )

        return self.repository.update(
            product,
        )