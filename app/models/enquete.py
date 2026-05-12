from dataclasses import dataclass, field, asdict
from typing import List, Optional
from abc import ABC, abstractmethod

# ── STATUS PATTERN ────────────────────────────────────────────────────────────
class EstadoEnquete(ABC):
    @abstractmethod
    def nome(self) -> str:
        pass

    @abstractmethod
    def pode_votar(self) -> bool:
        pass

    @abstractmethod
    def proximo_estado(self) -> Optional["EstadoEnquete"]:
        pass

    def __repr__(self):
        return self.nome()

class EstadoRascunho(EstadoEnquete):
    def nome(self): return "rascunho"
    def pode_votar(self): return False
    def proximo_estado(self): return EstadoAberta()

class EstadoAberta(EstadoEnquete):
    def nome(self): return "aberta"
    def pode_votar(self): return True
    def proximo_estado(self): return EstadoEncerrada()

class EstadoEncerrada(EstadoEnquete):
    def nome(self): return "encerrada"
    def pode_votar(self): return False
    def proximo_estado(self): return None

# ── MODELOS ───────────────────────────────────────────────────────────────────
@dataclass
class OpcaoVoto:
    id: int
    texto: str

    def to_dict(self):
        return asdict(self)

@dataclass
class Enquete:
    id: int
    titulo: str
    criador_id: int
    descricao: str = ""
    _estado: EstadoEnquete = field(default_factory=EstadoRascunho, repr=False)
    opcoes: List[OpcaoVoto] = field(default_factory=list)

    @property
    def estado(self) -> EstadoEnquete:
        return self._estado

    def pode_votar(self) -> bool:
        return self._estado.pode_votar()

    def transitar_para(self, nome_estado: str) -> None:
        proximo = self._estado.proximo_estado()
        if proximo is None or proximo.nome() != nome_estado:
            raise ValueError(f"Transição inválida: '{self._estado.nome()}' → '{nome_estado}'")
        self._estado = proximo

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descricao": self.descricao,
            "estado": self._estado.nome(),
            "opcoes": [o.to_dict() for o in self.opcoes],
            "criador_id": self.criador_id,
        }