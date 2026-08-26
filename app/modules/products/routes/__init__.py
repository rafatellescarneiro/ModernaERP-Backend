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

@products_bp.get("")
def get_products():

    repository = ProductRepository()

    service = ProductService(
        repository,
    )

    products = service.get_all()

    return jsonify(
        [
            {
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
                "previsaoMarketplace":(
                    product.previsao_marketplace.isoformat()
                    if product.previsao_marketplace
                    else None
                ),
                "etapa": product.etapa,
            }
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

        return jsonify({
            "id": created_product.id,
            "codigo": created_product. codigo,
            "sku": created_product.sku,
            "titulo": created_product.titulo,
            "descricao": created_product.descricao,
            "quantidade": created_product.quantidade,
            "etapa": created_product.etapa,
        }), 201

    except ValueError as error: 

        return jsonify({
            "message": str(error),
        }), 409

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

    return jsonify({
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
    })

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
    existing_product.sku = data["codigo"].strip()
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
    
    return jsonify({
            "id": updated_product.id,
            "codigo": updated_product.codigo,
            "sku": updated_product.sku,
            "titulo": updated_product.titulo,
            "descricao": updated_product.descricao,
            "quantidade": updated_product.quantidade,
            "dataCadastro": (
                updated_product.data_cadastro.isoformat()
                if updated_product.data_cadastro
                else None
            ),
            "previsaoMarketplace": (
                updated_product.previsao_marketplace.isoformat()
                if updated_product.previsao_marketplace
                else None
            ),
            "etapa": updated_product.etapa,
        })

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

    
    


