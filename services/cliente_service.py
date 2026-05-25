from sqlmodel import Session, select
from fastapi import HTTPException

from models.cliente import Cliente, ClienteCreate


# criar
def create_cliente(session: Session, data: ClienteCreate):
    cliente = Cliente.model_validate(data)

    session.add(cliente)
    session.commit()
    session.refresh(cliente)

    return cliente

# listar todos
def get_all(session: Session):
    out = session.exec(select(Cliente)).all()

    return out

# listar por id
def get_by_id(session: Session, id: int):
    out = session.get(Cliente, id)

    return out

# listar por nome
def get_by_nome(session: Session, nome: str):
    out = session.exec(select(Cliente).where(Cliente.nome == nome))

    return out