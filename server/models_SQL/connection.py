from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from typing import AsyncGenerator
from .models import Base
engine = create_async_engine('postgresql+psycopg://postgres:postgres@localhost/database_S')

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_= AsyncSession,
    expire_on_commit=False
)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session

        except Exception:
            await session.rollback()
            raise


async def check_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)