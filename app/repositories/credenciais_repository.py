from typing import Dict, Optional

class CredenciaisUsuarioRepository:
    def __init__(self):
        self._store: Dict[str, str] = {}

    def salvar(self, email: str, senha_hash: str) -> None:
        self._store[email] = senha_hash

    def buscar_senha(self, email: str) -> Optional[str]:
        return self._store.get(email)

    def existe(self, email: str) -> bool:
        return email in self._store