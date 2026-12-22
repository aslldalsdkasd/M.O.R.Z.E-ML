from fastapi import FastAPI
import uvicorn
from ..models_SQL.connection import check_db, engine
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    await check_db()
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

@app.get('/')
def get():
    return(engine)

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)