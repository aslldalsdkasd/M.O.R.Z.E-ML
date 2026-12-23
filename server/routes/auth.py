from fastapi import APIRouter, Depends, HTTPException
from server.models_SQL.connection import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from server.schema_pydantic.schemas import User_reg, User_req_resp
from sqlalchemy import select
from server.models_SQL.models import Client
from server.func_tools.auth_func import hashed_password

auth = APIRouter()
"""сделать перевод на страницу логин"""
@auth.post('/register',response_model=User_req_resp)
async def register(
        user: User_reg,
        db: AsyncSession = Depends(get_db),
):
    existing = await db.scalar(
        select(Client).where(Client.login == user.login)
    )

    if existing:
        raise HTTPException(status_code=400, detail='login alredy taken')

    client = Client(
        login=user.login,
        password_hash=hashed_password(password=user.password)
    )

    db.add(client)
    await db.commit()
    await db.refresh(client)
    return client


@auth.post('/login')
async def login(
    #shema,
    db: AsyncSession = Depends(get_db)
):
    ...
