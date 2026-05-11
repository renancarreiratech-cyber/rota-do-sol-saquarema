from flask import Blueprint, jsonify, request
from backend.services.categorias_service import listar_categorias, adicionar_categoria

categorias_bp = Blueprint("categorias", __name__)

@categorias_bp.route("/", methods=["GET"])
def get_categorias():
    categorias = listar_categorias()
    return jsonify(categorias)

@categorias_bp.route("/", methods=["POST"])
def add_categoria():
    data = request.json
    response, status = adicionar_categoria(data)
    return jsonify(response), status
