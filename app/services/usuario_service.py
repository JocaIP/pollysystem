from typing import List
from app.repositories.usuario_repository import UsuarioRepository
from app.models.usuario import Usuario

class UsuarioService:
    def __init__(self):
        self.repo = UsuarioRepository()

    def criar_usuario(self, nome: str, email: str) -> Usuario:
        if not email:
            raise ValueError("Email obrigatório")
        if self.repo.exists_by_email(email):
            raise ValueError("Email já cadastrado")
        return self.repo.add(Usuario(id=0, nome=nome, email=email))

    def listar_usuarios(self) -> List[Usuario]:
        return self.repo.get_all()