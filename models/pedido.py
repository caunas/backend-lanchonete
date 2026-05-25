# TABELA EH "produto"

from sqlmodel import SQLModel, Field
from typing import Optional

class PedidoBase(SQLModel):
    cliente_id: int
    produto_id: int

    quantidade: int


class PedidoRead(PedidoBase):
    id: int


class PedidoCreate(PedidoBase):
    produto_id: int
    cliente_id: int

    quantidade_id: int


class Pedido(SQLModel, table = True):
    __tablename__ = "pedido"
    id: Optional[int] = Field(default = None, primary_key = True)

    produto_id: int = Field(foreign_key="produto.id")
    cliente_id: int = Field(foreign_key="cliente.id")

    quantidade: int

