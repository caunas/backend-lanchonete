from sqlmodel import SQLModel, Field
from typing import Optional

class ClienteBase(SQLModel):
    nome: str


class ClienteRead(ClienteBase):
    id: int
    

class ClienteResponse(ClienteBase):
    id: int
    nome: str

    class Config:
        from_attributes = True

class ClienteCreate(ClienteBase):
    nome: str


class Cliente(ClienteBase, table = True):
    __tablename__ = "cliente"
    id: Optional[int] = Field(default = None, primary_key= True)
