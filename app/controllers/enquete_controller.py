from flask import Blueprint, request, jsonify
from app.dependencies import enquete_service

enquete_bp = Blueprint('enquete', __name__)


@enquete_bp.route("/enquetes", methods=['POST'])
def criar_enquete():
    dados = request.get_json() or {}
    titulo = (dados.get("titulo") or "").strip()
    descricao = dados.get("descricao", "")
    criador_id = dados.get("criador_id")
    opcoes = dados.get("opcoes", [])
    if not titulo or criador_id is None:
        return jsonify({"erro": "titulo e criador_id são obrigatórios"}), 400
    try:
        enquete = enquete_service.criar_enquete(titulo=titulo, descricao=descricao,
                                                criador_id=int(criador_id), opcoes_texto=opcoes)
        return jsonify(enquete.to_dict()), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@enquete_bp.route("/enquetes", methods=['GET'])
def listar_enquetes():
    return jsonify([e.to_dict() for e in enquete_service.listar_enquetes()]), 200


@enquete_bp.route("/enquetes/<int:enquete_id>", methods=['GET'])
def buscar_enquete(enquete_id):
    try:
        return jsonify(enquete_service.buscar_enquete(enquete_id).to_dict()), 200
    except LookupError as e:
        return jsonify({"erro": str(e)}), 404


@enquete_bp.route("/enquetes/<int:enquete_id>/estado", methods=['PATCH'])
def mudar_estado(enquete_id):
    dados = request.get_json() or {}
    novo_estado = (dados.get("estado") or "").strip()
    if not novo_estado:
        return jsonify({"erro": "campo 'estado' é obrigatório"}), 400
    try:
        return jsonify(enquete_service.mudar_estado(enquete_id, novo_estado).to_dict()), 200
    except LookupError as e:
        return jsonify({"erro": str(e)}), 404
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400