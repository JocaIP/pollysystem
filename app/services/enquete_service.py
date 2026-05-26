from typing import List
from app.repositories.enquete_repository import EnqueteRepository
from app.models.enquete import Enquete, OpcaoVoto, EstadoRascunho, EstadoAberta, EstadoEncerrada

# ── FACTORY PATTERN ───────────────────────────────────────────────────────────
class FabricaDeEnquetes:
    @staticmethod
    def criar(id, titulo, descricao, criador_id, opcoes_texto, estado: str = None) -> Enquete:
        opcoes = [OpcaoVoto(id=i + 1, texto=txt) for i, txt in enumerate(opcoes_texto)]
        # decide estado inicial se informado
        if estado:
            est = estado.lower()
            if est in ("aberta", "aberto"):
                inicial = EstadoAberta()
            elif est in ("encerrada", "fechada", "fechado"):
                inicial = EstadoEncerrada()
            elif est in ("rascunho", "draft"):
                inicial = EstadoRascunho()
            else:
                raise ValueError(f"Estado inicial inválido: {estado}")
        else:
            inicial = EstadoRascunho()
        return Enquete(id=id, titulo=titulo, descricao=descricao,
                       criador_id=criador_id, _estado=inicial, opcoes=opcoes)

# ── SERVICE LAYER ─────────────────────────────────────────────────────────────
class GerenciamentoEnqueteService:
    def __init__(self):
        self.repo = EnqueteRepository()
        self._counter = 1

    def criar_enquete(self, titulo, descricao, criador_id, opcoes_texto, estado: str = None) -> Enquete:
        if len(opcoes_texto) < 2:
            raise ValueError("A enquete precisa ter pelo menos 2 opções")
        enquete = FabricaDeEnquetes.criar(self._counter, titulo, descricao, criador_id, opcoes_texto, estado=estado)
        self._counter += 1
        self.repo.add(enquete)
        return enquete

    def listar_enquetes(self):
        return self.repo.get_all()

    def buscar_enquete(self, enquete_id: int) -> Enquete:
        enquete = self.repo.get_by_id(enquete_id)
        if not enquete:
            raise LookupError(f"Enquete {enquete_id} não encontrada")
        return enquete

    def mudar_estado(self, enquete_id: int, novo_estado: str) -> Enquete:
        enquete = self.buscar_enquete(enquete_id)
        enquete.transitar_para(novo_estado)
        return enquete