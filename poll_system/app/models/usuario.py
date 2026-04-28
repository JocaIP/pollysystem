# app/models/usuario.py
from pydantic import BaseModel

class Usuario(BaseModel):
    id: int
    nome: str
    email: str