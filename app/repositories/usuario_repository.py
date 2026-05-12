from typing import List, Optional
from app.models.usuario import Usuario

class UsuarioRepository:
    def __init__(self):
        self._usuarios: List[Usuario] = []
        self._counter: int = 1

    def add(self, usuario: Usuario) -> Usuario:
        if self.exists_by_email(usuario.email):
            raise ValueError("Email já cadastrado como usuário")
        usuario.id = self._counter
        self._counter += 1
        self._usuarios.append(usuario)
        return usuario

    def get_all(self) -> List[Usuario]:
        return list(self._usuarios)

    def get_by_id(self, usuario_id: int) -> Optional[Usuario]:
        return next((u for u in self._usuarios if u.id == usuario_id), None)

    def exists_by_email(self, email: str) -> bool:
        return any(u for u in self._usuarios if u.email == email)

    def get_by_email(self, email: str) -> Optional[Usuario]:
        return next((u for u in self._usuarios if u.email == email), None)