from fastapi import APIRouter, Depends
from sqlmodel import Session
from typing import List

from core.database import get_session
from models.pedido import PedidoCreate, PedidoRead, Pedido
from models.produto import Produto
from models.cliente import Cliente

from services.pedido_service import *

router = APIRouter(
    prefix="/Pedido",
    tags=["Pedido"]
)

@router.post("/novo", response_model = PedidoRead)
def novo_pedido(data: PedidoCreate,
                session: Session = Depends(get_session)
                ):
    return create_pedido(session, data)

@router.get("/", response_model = List[PedidoRead])
def get_all_pedidos(session: Session = Depends(get_session)):
    return get_all(session)

@router.get("/{id}")
def get_by_id_w_total(id,
                      session: Session = Depends(get_session)):
    pedido = get_by_id_pedido(session, id)

    valor_total = get_pedido_valor_total(session, id)

    return{
        "pedido": pedido.produto_id,
        "quantidade": pedido.quantidade,
        "cliente": pedido.cliente_id,
        "valor_total": valor_total
    }

@router.delete("/{id}", response_model = PedidoRead)
def deletar_por_id(id,
                   session: Session = Depends(get_session)):
    return delete_pedido(session, id)

@router.get("/total")
def total(session: Session = Depends(get_session)):
    return total_de_vendas(session)
