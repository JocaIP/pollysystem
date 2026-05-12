from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from app.dependencies import enquete_service

router = APIRouter()


@router.post("/enquetes")
async def criar_enquete(request: Request):
    dados = await request.json() if await request.body() else {}
    titulo = (dados.get("titulo") or "").strip()
    descricao = dados.get("descricao", "")
    criador_id = dados.get("criador_id")
    opcoes = dados.get("opcoes", [])
    if not titulo or criador_id is None:
        return JSONResponse({"erro": "titulo e criador_id são obrigatórios"}, status_code=400)
    try:
        enquete = enquete_service.criar_enquete(titulo=titulo, descricao=descricao,
                                                criador_id=int(criador_id), opcoes_texto=opcoes)
        return JSONResponse(enquete.to_dict(), status_code=201)
    except ValueError as e:
        return JSONResponse({"erro": str(e)}, status_code=400)


@router.get("/enquetes")
async def listar_enquetes():
    return JSONResponse([e.to_dict() for e in enquete_service.listar_enquetes()], status_code=200)


@router.get("/enquetes/{enquete_id}")
async def buscar_enquete(enquete_id: int):
    try:
        return JSONResponse(enquete_service.buscar_enquete(enquete_id).to_dict(), status_code=200)
    except LookupError as e:
        return JSONResponse({"erro": str(e)}, status_code=404)


@router.patch("/enquetes/{enquete_id}/estado")
async def mudar_estado(enquete_id: int, request: Request):
    dados = await request.json() if await request.body() else {}
    novo_estado = (dados.get("estado") or "").strip()
    if not novo_estado:
        return JSONResponse({"erro": "campo 'estado' é obrigatório"}, status_code=400)
    try:
        return JSONResponse(enquete_service.mudar_estado(enquete_id, novo_estado).to_dict(), status_code=200)
    except LookupError as e:
        return JSONResponse({"erro": str(e)}, status_code=404)
    except ValueError as e:
        return JSONResponse({"erro": str(e)}, status_code=400)