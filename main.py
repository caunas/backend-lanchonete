from fastapi import FastAPI, APIRouter
from contextlib import asynccontextmanager

from core.database import create_db
from router.produto_router import router as produto_router
from router.cliente_router import router as cliente_router
from router.pedido_router import router as pedido_router

from models.cliente import Cliente
from models.produto import Produto
from models.pedido import Pedido

"""
@app.on_event("startup")
def on_startup():
    create_db()
"""

@asynccontextmanager
async def lifespan(app: FastAPI):
    # criar banco de dados ao inicializar
    create_db()

    yield

    
app = FastAPI(lifespan=lifespan)


app.include_router(
        produto_router,
        prefix = "/api"
        )

app.include_router(
    cliente_router,
    prefix="/api"
)

app.include_router(
    pedido_router,
    prefix="/api"
)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

