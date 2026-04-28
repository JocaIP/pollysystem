from app.repositories.usuario_repository import UsuarioRepository
from app.models.usuario import Usuario

class UsuarioService:
    def __init__(self):
        self.repo = UsuarioRepository()

    def criar_usuario(self, usuario: Usuario):
        if not usuario.email:
            raise Exception("Email obrigatório")
        self.repo.add(usuario)

    def listar_usuarios(self):
        return self.repo.get_all()