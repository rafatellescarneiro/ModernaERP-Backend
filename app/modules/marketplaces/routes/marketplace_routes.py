from flask import (
    Blueprint,
    jsonify,
    request,
)

from ..repositories.marketplace_repository import(
    MarketplaceRepository
)

from ..services.marketplace_service import(
    MarketplaceService,
)

marketplaces_bp = Blueprint(
    "marketplaces",
    __name__,
    url_prefix="/api/marketplaces",
)

def serialize_marketplace(
    marketplace,
):
    return {
        "id": marketplace.id,
        "nome": marketplace.nome,
        "ativo": marketplace.ativo,
    }



@marketplaces_bp.get("")
def get_marketplaces():

    repository = MarketplaceRepository()
    service = MarketplaceService(
        repository,
    )

    marketplaces = service.get_all()

    return jsonify([
        serialize_marketplace(
            marketplace,
        )
        for marketplace in marketplaces
    ])


@marketplaces_bp.post("")
def create_marketplace():

    data = request.get_json(
        silent=True
    )

    if not data:
        return jsonify({
            "message":
                "O corpo da requisição é obrigatório."
        }), 400

    nome = data.get("nome")

    if not nome:
        return jsonify({
            "message":
                "O nome do marketplace é obrigatório."
        }), 400

    repository = MarketplaceRepository()

    service = MarketplaceService(
        repository,
    )

    try:
        marketplace = service.create(
            nome,
        )

    except ValueError as error:
        return jsonify({
            "message":str(error)
        }), 400

    return jsonify(
        serialize_marketplace(
            marketplace,
        )
    ), 201

@marketplaces_bp.get(
        "/<int:marketplace_id>"
    )
def get_marketplace(
    marketplace_id: int,
):
    
    repository = MarketplaceRepository()

    service = MarketplaceService(
        repository,
    )

    try:
        marketplace = service.get_by_id(
            marketplace_id,
        )

    except ValueError as error:
        return jsonify({
            "message": str(error),
        }), 404

    return jsonify(
        serialize_marketplace(
            marketplace,
        )
    )

@marketplaces_bp.put(
        "/<int:marketplace_id>"
    )
def update_marketplaces(
    marketplace_id: int,
):

    data = request.get_json(
        silent=True
    )

    if not data :
        return jsonify({
            "message":
                "O corpo da requisição é obrigatório."
        }), 400

    nome = data.get("nome")

    if not nome:
        return jsonify({
            "message":
                "O nome do marketplace é obrigatório."
        }), 400    

    repository = MarketplaceRepository()

    service = MarketplaceService(
        repository,
    )

    try:
        marketplace = service.update(
            marketplace_id,
            nome,
        )

    except ValueError as error:
        message = str(error)

        status_code = (
            404
            if message
            == "Marketplace não encontrado."
            else 400
        )

        return jsonify({
            "message": message,
        }), status_code

    return jsonify(
        serialize_marketplace(
            marketplace,
        )
    )

@marketplaces_bp.patch(
    "/<int:marketplace_id>/active"
)
def update_marketplace_active(
    marketplace_id: int,
):
    data= request.get_json(
        silent=True
    )

    if not data:
        return jsonify({
            "message":
                "O corpo da requisição é obrigatório."
        }), 400

    ativo = data.get("ativo")

    if not isinstance(
        ativo,
        bool,
    ):
        return jsonify({
            "message":
                "O campo ativo deve ser booleano."
        }), 400

    repository = MarketplaceRepository()
    
    service = MarketplaceService(
        repository,
    )

    try: 
        marketplace = (
            service.update_active(
                marketplace_id,
                ativo,
            )
        )

    except ValueError as error:
        return jsonify({
            "message": str(error),
        }), 404

    return jsonify(
        serialize_marketplace(
            marketplace,
        )
    )