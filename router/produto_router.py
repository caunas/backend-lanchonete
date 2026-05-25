from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from typing import List

from models.produto import ProdutoCreate, ProdutoRead
from core.database import get_session
from services.produto_service import *
from models.produto import Produto

router = APIRouter(prefix="/produto",tags=["Produto"])

@router.post("/novo", response_model = ProdutoRead)
def post_produto(data: ProdutoCreate, 
                 session: Session = Depends(get_session)
                 ):
        return create_produto(session, data)


@router.get("/", response_model = List[ProdutoRead])
def produto_getAll(
        session: Session = Depends(get_session)
        ):
    produtos = list_all_produtos(session)

    return produtos


@router.get("/{id}", response_model = ProdutoRead)
def produto_getById(id,
                    session: Session = Depends(get_session)):
      return list_by_id_produto(session, id)


@router.delete("/{id}", response_model = ProdutoRead)
def produto_deleteById(id,
                       session: Session = Depends(get_session)):
      return delete_produto(session, id)
      
