from fastapi import FastAPI
import unicorn
from ..models_SQL.connection import check_db, engine
from contextlib import asynccontextmanager
from .auth import auth as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await check_db()
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(auth_router)

@app.get('/')
def get():
    return('its work')

