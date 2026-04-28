from app.models.usuario import Usuario

class UsuarioRepository:
    def __init__(self):
        self.usuarios = []

    def add(self, usuario: Usuario):
        self.usuarios.append(usuario)

    def get_all(self):
        return self.usuarios