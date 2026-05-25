from fastapi import FastAPI, APIRouter
from contextlib import asynccontextmanager

from core.database import create_db
from router.produto_router import router as produto_router

"""
@app.on_event("startup")
def on_startup():
    create_db()
"""

@asynccontextmanager
async def lifespan(app: FastAPI):
    # criar banco de dados ao inicializar
    create_db()
    
    
app = FastAPI()


app.include_router(
        produto_router,
        prefix = "/api"
        )


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

