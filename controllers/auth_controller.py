from app.dependencies import autenticacao_service, usuario_service
from app.models.credenciais import Credenciais


class AuthController:
    """Adapter controller between the desktop UI and the existing autenticacao/usuario services."""
    def register(self, nome: str, email: str, senha: str):
        autenticacao_service.registrar(email, senha)
        try:
            user = usuario_service.criar_usuario(nome=nome, email=email)
            return user
        except ValueError:
            # if user already exists, return existing
            return usuario_service.repo.get_by_email(email)

    def login(self, email: str, senha: str):
        token = autenticacao_service.login(Credenciais(email=email, senha=senha))
        user = usuario_service.repo.get_by_email(email)
        return {"token": token.token, "user": user}
