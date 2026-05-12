from dataclasses import dataclass, asdict

@dataclass
class Usuario:
    id: int
    nome: str
    email: str

    def to_dict(self):
        return asdict(self)