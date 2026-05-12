from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse
from app.dependencies import autenticacao_service, usuario_service
from app.models.credenciais import Credenciais

router = APIRouter()


@router.post("/auth/registrar")
async def registrar(request: Request):
    dados = await request.json() if await request.body() else {}
    nome = (dados.get("nome") or "").strip()
    email = (dados.get("email") or "").strip()
    senha = dados.get("senha", "")
    if not email or not senha:
        return JSONResponse({"erro": "email e senha são obrigatórios"}, status_code=400)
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
        return JSONResponse({"msg": "Usuário registrado com sucesso"}, status_code=201)
    except ValueError as e:
        return JSONResponse({"erro": str(e)}, status_code=400)


@router.post("/auth/login")
async def login(request: Request):
    dados = await request.json() if await request.body() else {}
    email = (dados.get("email") or "").strip()
    senha = dados.get("senha", "")
    if not email or not senha:
        return JSONResponse({"erro": "email e senha são obrigatórios"}, status_code=400)
    try:
        token = autenticacao_service.login(Credenciais(email=email, senha=senha))
        return JSONResponse(token.to_dict(), status_code=200)
    except ValueError as e:
        return JSONResponse({"erro": str(e)}, status_code=401)