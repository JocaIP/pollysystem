from typing import List
from app.models.voto import Voto

class VotoRepository:
    def __init__(self):
        self._votos: List[Voto] = []
        self._counter: int = 1

    def add(self, voto: Voto) -> Voto:
        voto.id = self._counter
        self._counter += 1
        self._votos.append(voto)
        return voto

    def get_by_enquete(self, enquete_id: int) -> List[Voto]:
        return [v for v in self._votos if v.enquete_id == enquete_id]

    def ja_votou(self, enquete_id: int, usuario_id: int) -> bool:
        return any(v for v in self._votos if v.enquete_id == enquete_id and v.usuario_id == usuario_id)