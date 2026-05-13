from typing import List, Optional
from app.models.enquete import Enquete

class EnqueteRepository:
    def __init__(self):
        self._enquetes: List[Enquete] = []

    def add(self, enquete: Enquete) -> Enquete:
        self._enquetes.append(enquete)
        return enquete

    def get_all(self) -> List[Enquete]:
        return list(self._enquetes)

    def get_by_id(self, enquete_id: int) -> Optional[Enquete]:
        return next((e for e in self._enquetes if e.id == enquete_id), None)