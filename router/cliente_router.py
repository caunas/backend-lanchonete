from fastapi import APIRouter, Depends
from sqlmodel import Session
from typing import List

from models.cliente import ClienteCreate, ClienteRead, ClienteResponse
from services.cliente_service import *
from core.database import get_session
from models.cliente import Cliente

router = APIRouter(
    prefix="/cliente",
    tags=["Cliente"]
)

@router.post("/", response_model= ClienteResponse)
def post_cliente(data: ClienteCreate,
                 session: Session = Depends(get_session)
                 ):
    return create_cliente(session, data)


@router.get("/", response_model=List[ClienteResponse])
def get_clientes(session: Session = Depends(get_session)):
    clientes = get_all(session)

    return clientes


@router.get("/{id}", response_model = ClienteResponse)
def get_cliente_by_id(id, 
                      session: Session = Depends(get_session),):
    return get_by_id(session, id)


@router.get("/by_name/{nome}", response_model = List[ClienteResponse])
def get_cliente_by_nome(nome,
                        session: Session = Depends(get_session)):
    return get_by_nome(session = session, nome = nome)

