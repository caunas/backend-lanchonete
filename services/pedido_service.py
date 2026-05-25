from sqlmodel import Session, select
from fastapi import HTTPException

from models.pedido import Pedido, PedidoCreate, PedidoRead
from models.produto import Produto

def create_pedido(session: Session, data: PedidoCreate):

    # verifica produto
    produto = session.get(Produto, data.produto_id)

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado."
        )
    # valida modelo
    pedido = Pedido.model_validate(data)

    # xdd
    session.add(pedido)
    session.commit()
    session.refresh(pedido)

def get_all(session: Session):
    out = session.exec(select(Pedido)).all()

    return out

def get_by_id_pedido(session: Session, id: int):
    out = session.get(Pedido, id)

    return out

def delete_pedido(session: Session, id: int):
    pedido = session.get(Pedido, id)

    if not pedido:
        raise HTTPException(
            status_code=404,
            detailt="Pedido não encontrado"
        )
    
    session.delete(pedido)
    session.commit()

    return pedido

# Agr q vem a coisa boa, hahaha

def get_pedido_valor_total(session: Session, id: int):
    pedido = session.get(Pedido, id)
    produto = session.get(Produto, pedido.produto_id)

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )
    
    out = pedido.quantidade * produto.preco

    return out

def total_de_vendas(session: Session):
    pedidos = session.exec(
        select(Pedido, Produto)
        .join(
            Produto,
            Pedido.produto_id == Produto.id
        )
    ).all()

    total = 0

    for pedido, produto in pedidos:

        subtotal = (
            pedido.quantidade * produto.preco
        )

        total += subtotal

    return {
        "total": total
    }