from app.dependencies import usuario_service


class UserController:
    def list_users(self):
        return usuario_service.listar_usuarios()
