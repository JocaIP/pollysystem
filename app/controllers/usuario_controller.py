from flask import Blueprint, request, jsonify
from app.dependencies import usuario_service

usuario_bp = Blueprint('usuario', __name__)


@usuario_bp.route("/usuarios", methods=['POST'])
def criar():
    dados = request.get_json() or {}
    nome = (dados.get("nome") or "").strip()
    email = (dados.get("email") or "").strip()
    if not nome or not email:
        return jsonify({"erro": "nome e email são obrigatórios"}), 400
    try:
        usuario = usuario_service.criar_usuario(nome=nome, email=email)
        return jsonify(usuario.to_dict()), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@usuario_bp.route("/usuarios", methods=['GET'])
def listar():
    return jsonify([u.to_dict() for u in usuario_service.listar_usuarios()]), 200