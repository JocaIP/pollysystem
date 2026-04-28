from fastapi import APIRouter
from app.services.usuario_service import UsuarioService
from app.models.usuario import Usuario

router = APIRouter()
service = UsuarioService()

@router.post("/usuarios")
def criar(usuario: Usuario):
    service.criar_usuario(usuario)
    return {"msg": "Usuário criado"}

@router.get("/usuarios")
def listar():
    return service.listar_usuarios()