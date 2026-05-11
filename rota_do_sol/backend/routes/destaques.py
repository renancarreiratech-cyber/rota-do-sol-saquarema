from flask import Blueprint, jsonify, request
from backend.services.destaques_service import listar_destaques, adicionar_destaque

destaques_bp = Blueprint("destaques", __name__)

@destaques_bp.route("/", methods=["GET"])
def get_destaques():
    destaques = listar_destaques()
    return jsonify(destaques)

@destaques_bp.route("/", methods=["POST"])
def add_destaque():
    data = request.json
    response, status = adicionar_destaque(data)
    return jsonify(response), status
