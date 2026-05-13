from flask import Blueprint, request, jsonify
from app.dependencies import voto_service

voto_bp = Blueprint('voto', __name__)


@voto_bp.route("/votos", methods=['POST'])
def registrar_voto():
    dados = request.get_json() or {}
    enquete_id = dados.get("enquete_id")
    opcao_id = dados.get("opcao_id")
    usuario_id = dados.get("usuario_id")
    if any(v is None for v in [enquete_id, opcao_id, usuario_id]):
        return jsonify({"erro": "enquete_id, opcao_id e usuario_id são obrigatórios"}), 400
    try:
        voto = voto_service.registrar_voto(int(enquete_id), int(opcao_id), int(usuario_id))
        return jsonify(voto.to_dict()), 201
    except LookupError as e:
        return jsonify({"erro": str(e)}), 404
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@voto_bp.route("/votos/resultado/<int:enquete_id>", methods=['GET'])
def resultado(enquete_id):
    return jsonify({str(k): v for k, v in voto_service.resultado_enquete(enquete_id).items()}), 200