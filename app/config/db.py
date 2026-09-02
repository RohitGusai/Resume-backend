from sqlalchemy import MetaData
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
import os
from dotenv import load_dotenv

load_dotenv()

db_username = os.environ.get("Database_username")
db_password = os.environ.get("Database_password")
db_name = os.environ.get("Database_name")
db_host = os.environ.get("Database_host", "localhost")
db_port = os.environ.get("Database_port", "1100")


DATABASE_URL = (
    f"postgresql+asyncpg://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}"
)



DEFAULT_SCHEMA_NAME = "resume"

metadata = MetaData(schema=DEFAULT_SCHEMA_NAME)


class Base(DeclarativeBase):
    metadata = metadata


engine = create_async_engine(DATABASE_URL, echo=True, future=True)

AsyncSessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
