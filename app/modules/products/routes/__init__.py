from uuid import uuid4

from flask import (
    Blueprint, 
    jsonify,
    request,
)

from app.modules.products.models.product import Product
from app.modules.products.repositories import ProductRepository
from app.modules.products.services import ProductService

products_bp = Blueprint(
    "products",
    __name__,
    url_prefix="/api/products",
)

def serialize_product(
    product: Product,
) -> dict:

    return {
        "id": product.id,
        "codigo": product.codigo,
        "sku": product.sku,
        "titulo": product.titulo,
        "descricao": product.descricao,
        "quantidade": product.quantidade,
        "dataCadastro": (
            product.data_cadastro.isoformat()
            if product.data_cadastro
            else None
        ),
        "previsaoMarketplace": (
            product.previsao_marketplace.isoformat()
            if product.previsao_marketplace
            else None
        ),
        "etapa": product.etapa,
        "marketplaces": [
            {
                "id":
                    marketplace.id,

                "marketplace_id":
                    marketplace.marketplace_id,

                "marketplace":(
                    marketplace.marketplace_data.nome,
                ),

                "status":
                    marketplace.status,
            }

            for marketplace
            in product.marketplaces
        ],
    }

@products_bp.get("")
def get_products():

    repository = ProductRepository()

    service = ProductService(
        repository,
    )

    products = service.get_all()

    return jsonify(
        [
            serialize_product(product)
            for product in products
        ]
    
    )

@products_bp.post("")
def create_product():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "message": "O corpo da requisição é obrigatório"
        }), 400

    required_fields = [
        "codigo",
        "sku",
        "titulo",
    ]

    missing_fields = [
        field
        for field in required_fields
        if not data.get(field)
    ]

    if missing_fields:  
        return jsonify({
            "message": "Campos obrigatorios não informados.",
            "fields": missing_fields,
        }), 400

    try:
        product = Product(
            id=str(uuid4()),
            codigo=data["codigo"].strip(),
            sku=data["sku"].strip(),
            titulo=data["titulo"].strip(),
            descricao=data.get(
                "descricao",
                ""
            ),
            quantidade=data.get(
                "quantidade",
                0
            ),
            etapa=data.get(
                "etapa",
                "ERP",
            )
        )

        repository = ProductRepository()

        service = ProductService(
            repository,
        )

        created_product = service.create(
            product,
        )

        return jsonify(
            serialize_product(created_product)
        ), 201

    except ValueError as error: 

        return jsonify({
            "message": str(error),
        }), 409


@products_bp.get("/search")
def search_products():

    term = request.args.get(
        "term",
        "",
    )

    repository = ProductRepository()

    service = ProductService(
        repository,
    )

    products = service.search(
        term,
    )

    return jsonify(
        [
            serialize_product(product)
            for product in products
        ]
    )


@products_bp.get("/<product_id>")
def get_product(product_id: str):

    repository = ProductRepository()

    service = ProductService(
        repository,
    )

    product = service.get_by_id(
        product_id,
    )

    if product is None:
        return jsonify({
            "message": "Produto não encontrado."
        }), 404

    return jsonify(
        serialize_product(product)
    )

@products_bp.put("/<product_id>")
def update_product(product_id: str):

    data = request.get_json(silent=True)

    if not data:
            return jsonify({
                "message": "O corpo da requisição é obrigatório"
            }), 400

    repository = ProductRepository()

    service = ProductService(
            repository,
        )

    existing_product = service.get_by_id(
        product_id,
    )

    if existing_product is None:
        return jsonify({
            "message": "Produto não encontrado."
        }), 404


    required_fields = [
        "codigo",
        "sku",
        "titulo",
    ]

    missing_fields = [
        field
        for field in required_fields
        if not data.get(field)
    ]

    if missing_fields:
        return jsonify({
            "message": "Campos obrigatórios não informados.",
            "fields": missing_fields,
        }), 400

    existing_product.codigo = data["codigo"].strip()
    existing_product.sku = data["sku"].strip()
    existing_product.titulo = data["titulo"].strip()
    existing_product.descricao = data.get(
        "descricao",
        "",
    )
    existing_product.quantidade = data.get(
        "quantidade",
        0,
    )
    existing_product.etapa = data.get(
        "etapa",
        existing_product.etapa,
    )

    try: 

        updated_product = service.update(
            existing_product,
        )

    except ValueError as error:

        return jsonify({
            "message": str(error)
        }), 409
    
    return jsonify(
            serialize_product(updated_product)
            )

@products_bp.patch("/<product_id>/step")
def update_product_step(
    product_id: str,
):

    data = request.get_json(
        silent = True,
    )

    if not data:
        return jsonify({
            "message":
                "O corpo da requisição é obrigatório."
        }), 400
    
    step = data.get(
        "step",
    )

    if not step:
        return jsonify({
            "message":
                "A etapa é obrigatória."
        }), 400

    repository = ProductRepository()

    service = ProductService(
        repository,
    )

    try:

        product = service.update_step(
            product_id,
            step,
        )

    except ValueError as error:

        message = str(error)

        status_code = (
            404
            if message == "Produto não encontrado."
            else 400
        )

        return jsonify({
            "message": message,
        }), status_code

    return jsonify(
        serialize_product(
            product,
        )
    )


@products_bp.delete("/<product_id>")
def delete_product(product_id: str):

    repository = ProductRepository()

    service = ProductService(
        repository,
    )
    
    try:

        service.delete(
            product_id,
        )

    except ValueError as error:

        return jsonify({
            "message": str(error)
        }), 404

    return jsonify({
        "message": "Produto excluído com sucesso."
    }), 200


@products_bp.post("/<product_id>/marketplaces")
def add_product_marketplace(product_id: str):

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "message": "O corpo da requisição é obirgatório."
        }), 400

    marketplace_id = data.get(
            "marketplace_id",
        )


    if marketplace_id is None:
        return jsonify({
            "message":
                "O marketplace é obrigatório."
        }), 400

    repository = ProductRepository()

    service = ProductService(repository)

    try:
        product = service.add_marketplace(
            product_id,
            marketplace_id,
        )
    except ValueError as error:
        message = str(error)

        status_code = (
            404
            if message in {
                "Produto não encontrado.",
                "Marketplace não encontrado."
            }
            else 400
        )

        return jsonify({
            "message": message,
        }), status_code
    
    return jsonify(
        serialize_product(product)
    ), 201

@products_bp.patch(
    "/<product_id>/marketplaces/<int:product_marketplace_id>/status"
)
def update_marketplace_status(
    product_id: str,
    product_marketplace_id: int,
): 
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "message": "O corpo da requisição é obrigatório."
        }), 400

    status = data.get("status")

    if not status:
        return jsonify({
            "message": "O status é obrigatório."
        }), 400

    repository = ProductRepository()
    service = ProductService(repository)

    try:
        product = service.update_marketplace_status(
            product_id,
            product_marketplace_id,
            status,
        )

    except ValueError as error:
        message = str(error)

        status_code = (
            404
            if message in {
                "Produto não encontrado.",
                "Marketplace não encontrado."
            }
            else 400
        )

        return jsonify({
            "message": message,
        }), status_code

    return jsonify(
        serialize_product(product)
    )

@products_bp.delete(
    "/<product_id>/marketplaces/<int:product_marketplace_id>"
)
def delete_product_marketplace(
    product_id:str,
    product_marketplace_id: int,
):

    repository = ProductRepository()

    service = ProductService(repository)

    try:
        product = service.delete_marketplace(
            product_id,
            product_marketplace_id,
        )
    except ValueError as error:
        message = str(error)

        return jsonify({
            "message": message,
        }), 400

    return jsonify(
        serialize_product(product)
    )


    


