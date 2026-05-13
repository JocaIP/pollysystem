from dataclasses import dataclass

@dataclass
class Credenciais:
    email: str
    senha: str

@dataclass
class Token:
    token: str
    tipo: str = "Bearer"

    def to_dict(self):
        return {"token": self.token, "tipo": self.tipo}