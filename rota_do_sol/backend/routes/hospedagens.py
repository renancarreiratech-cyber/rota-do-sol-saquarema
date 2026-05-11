from flask import Blueprint, jsonify, request
from backend.services.hospedagens_service import listar_hospedagens, adicionar_hospedagem

hospedagens_bp = Blueprint("hospedagens", __name__)

@hospedagens_bp.route("/", methods=["GET"])
def get_hospedagens():
    hospedagens = listar_hospedagens()
    return jsonify(hospedagens)

@hospedagens_bp.route("/", methods=["POST"])
def add_hospedagem():
    data = request.json
    response, status = adicionar_hospedagem(data)
    return jsonify(response), status
