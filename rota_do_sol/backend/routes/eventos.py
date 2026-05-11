from flask import Blueprint, jsonify, request
from backend.services.eventos_service import listar_eventos, adicionar_evento

eventos_bp = Blueprint("eventos", __name__)

@eventos_bp.route("/", methods=["GET"])
def get_eventos():
    eventos = listar_eventos()
    return jsonify(eventos)

@eventos_bp.route("/", methods=["POST"])
def add_evento():
    data = request.json
    response, status = adicionar_evento(data)
    return jsonify(response), status
