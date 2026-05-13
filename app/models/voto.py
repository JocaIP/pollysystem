from dataclasses import dataclass, asdict

@dataclass
class Voto:
    id: int
    enquete_id: int
    opcao_id: int
    usuario_id: int

    def to_dict(self):
        return asdict(self)