from flask import Blueprint, request, jsonify
from app.dependencies import autenticacao_service, usuario_service
from app.models.credenciais import Credenciais

auth_bp = Blueprint('auth', __name__)


@auth_bp.route("/auth/registrar", methods=['POST'])
def registrar():
    dados = request.get_json() or {}
    nome = (dados.get("nome") or "").strip()
    email = (dados.get("email") or "").strip()
    senha = dados.get("senha", "")
    if not email or not senha:
        return jsonify({"erro": "email e senha são obrigatórios"}), 400
    try:
        # create credentials
        autenticacao_service.registrar(email, senha)
        # optionally create a user record when nome is provided
        if nome:
            try:
                usuario_service.criar_usuario(nome=nome, email=email)
            except ValueError:
                # if user create fails (e.g., duplicate), ignore because credentials were created
                pass
        return jsonify({"msg": "Usuário registrado com sucesso"}), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400


@auth_bp.route("/auth/login", methods=['POST'])
def login():
    dados = request.get_json() or {}
    email = (dados.get("email") or "").strip()
    senha = dados.get("senha", "")
    if not email or not senha:
        return jsonify({"erro": "email e senha são obrigatórios"}), 400
    try:
        token = autenticacao_service.login(Credenciais(email=email, senha=senha))
        return jsonify(token.to_dict()), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 401