import hashlib
import time
from app.repositories.credenciais_repository import CredenciaisUsuarioRepository
from app.models.credenciais import Credenciais, Token

class AutenticacaoService:
    def __init__(self):
        self.repo = CredenciaisUsuarioRepository()

    def registrar(self, email: str, senha: str) -> None:
        if self.repo.existe(email):
            raise ValueError("Email já cadastrado")
        self.repo.salvar(email, self._hash(senha))

    def login(self, credenciais: Credenciais) -> Token:
        senha_armazenada = self.repo.buscar_senha(credenciais.email)
        if not senha_armazenada:
            raise ValueError("Usuário não encontrado")
        if senha_armazenada != self._hash(credenciais.senha):
            raise ValueError("Senha incorreta")
        return Token(token=self._gerar_token(credenciais.email))

    def validar_token(self, token: str) -> bool:
        return bool(token) and token.startswith("jwt_") and len(token) > 10

    @staticmethod
    def _hash(senha: str) -> str:
        return hashlib.sha256(senha.encode()).hexdigest()

    @staticmethod
    def _gerar_token(email: str) -> str:
        return "jwt_" + hashlib.sha256(f"{email}{time.time()}".encode()).hexdigest()