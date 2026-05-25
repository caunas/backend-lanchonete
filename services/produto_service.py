from sqlmodel import Session, select
from fastapi import HTTPException

from models.produto import Produto, ProdutoCreate

def create_produto(session: Session, data: ProdutoCreate):
    produto = Produto.model_validate(data)

    session.add(produto)
    session.commit()
    session.refresh(produto)

    return produto

def list_all_produtos(session: Session):
    out = session.exec(select(Produto)).all()

    return out

def list_by_id_produto(session: Session, id: int):
    out = session.get(Produto, id)

    return out

def delete_produto(session: Session, id: int):
    produto = session.get(Produto, id) 

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    session.delete(produto)
    session.commit()

    return produto

