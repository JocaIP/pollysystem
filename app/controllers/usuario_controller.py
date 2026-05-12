from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from app.dependencies import usuario_service

router = APIRouter()


@router.post("/usuarios")
async def criar(request: Request):
    dados = await request.json() if await request.body() else {}
    nome = (dados.get("nome") or "").strip()
    email = (dados.get("email") or "").strip()
    if not nome or not email:
        return JSONResponse({"erro": "nome e email são obrigatórios"}, status_code=400)
    try:
        usuario = usuario_service.criar_usuario(nome=nome, email=email)
        return JSONResponse(usuario.to_dict(), status_code=201)
    except ValueError as e:
        return JSONResponse({"erro": str(e)}, status_code=400)


@router.get("/usuarios")
async def listar():
    return JSONResponse([u.to_dict() for u in usuario_service.listar_usuarios()], status_code=200)