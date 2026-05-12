from typing import List, Dict
from abc import ABC, abstractmethod
from app.repositories.voto_repository import VotoRepository
from app.repositories.enquete_repository import EnqueteRepository
from app.models.voto import Voto

# ── OBSERVER PATTERN ──────────────────────────────────────────────────────────
class ObservadorVoto(ABC):
    @abstractmethod
    def notificar(self, enquete_id: int, resultado: Dict[int, int]) -> None:
        pass

class AtualizacaoResultadosObserver(ObservadorVoto):
    def notificar(self, enquete_id, resultado):
        print(f"[Observer] Resultados atualizados — enquete {enquete_id}: {resultado}")

class NotificacaoResultadoTempoReal(ObservadorVoto):
    def notificar(self, enquete_id, resultado):
        print(f"[Observer] 🔔 Notificação tempo real — enquete {enquete_id}: {resultado}")

# ── SERVICE LAYER ─────────────────────────────────────────────────────────────
class ProcessamentoVotoService:
    def __init__(self, enquete_repo: EnqueteRepository):
        self.repo = VotoRepository()
        self.enquete_repo = enquete_repo
        self._observers: List[ObservadorVoto] = [
            AtualizacaoResultadosObserver(),
            NotificacaoResultadoTempoReal(),
        ]

    def registrar_voto(self, enquete_id, opcao_id, usuario_id) -> Voto:
        enquete = self.enquete_repo.get_by_id(enquete_id)
        if not enquete:
            raise LookupError("Enquete não encontrada")
        if not enquete.pode_votar():
            raise ValueError("Só é possível votar em enquetes abertas")
        if self.repo.ja_votou(enquete_id, usuario_id):
            raise ValueError("Usuário já votou nesta enquete")
        if opcao_id not in [o.id for o in enquete.opcoes]:
            raise ValueError("Opção inválida para esta enquete")
        voto = Voto(id=0, enquete_id=enquete_id, opcao_id=opcao_id, usuario_id=usuario_id)
        self.repo.add(voto)
        resultado = self._calcular_resultado(enquete_id)
        self._notificar_observers(enquete_id, resultado)
        return voto

    def resultado_enquete(self, enquete_id) -> Dict[int, int]:
        return self._calcular_resultado(enquete_id)

    def _calcular_resultado(self, enquete_id) -> Dict[int, int]:
        resultado: Dict[int, int] = {}
        for v in self.repo.get_by_enquete(enquete_id):
            resultado[v.opcao_id] = resultado.get(v.opcao_id, 0) + 1
        return resultado

    def _notificar_observers(self, enquete_id, resultado):
        for obs in self._observers:
            obs.notificar(enquete_id, resultado)