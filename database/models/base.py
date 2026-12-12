import os
from datetime import datetime

from sqlalchemy import func, DateTime
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

engine = create_async_engine(os.getenv('SQLALHEMY_URL'))
local_session = async_sessionmaker(bind=engine, expire_on_commit=False)


class Base(AsyncAttrs, DeclarativeBase):
    id : Mapped[int] = mapped_column(primary_key=True, auto_increment=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )


async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)