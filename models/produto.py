from sqlmodel import SQLModel, Field, Relationship
from typing import Optional

class ProdutoBase(SQLModel):
    nome:str
    preco: float


class ProdutoCreate(ProdutoBase):
    nome: str
    preco: float


class ProdutoResponse(ProdutoBase):
    int: int
    nome: str
    preco: float

    class Config:
        from_attributes = True


class ProdutoRead(ProdutoBase):
    id: int


class Produto(ProdutoBase, table = True):
    __tablename__ = "produto"

    id: Optional[int] = Field(default = None, primary_key = True)


