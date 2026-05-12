from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from app.dependencies import voto_service

router = APIRouter()


@router.post("/votos")
async def registrar_voto(request: Request):
    dados = await request.json() if await request.body() else {}
    enquete_id = dados.get("enquete_id")
    opcao_id = dados.get("opcao_id")
    usuario_id = dados.get("usuario_id")
    if any(v is None for v in [enquete_id, opcao_id, usuario_id]):
        return JSONResponse({"erro": "enquete_id, opcao_id e usuario_id são obrigatórios"}, status_code=400)
    try:
        voto = voto_service.registrar_voto(int(enquete_id), int(opcao_id), int(usuario_id))
        return JSONResponse(voto.to_dict(), status_code=201)
    except LookupError as e:
        return JSONResponse({"erro": str(e)}, status_code=404)
    except ValueError as e:
        return JSONResponse({"erro": str(e)}, status_code=400)


@router.get("/votos/resultado/{enquete_id}")
async def resultado(enquete_id: int):
    return JSONResponse({str(k): v for k, v in voto_service.resultado_enquete(enquete_id).items()}, status_code=200)