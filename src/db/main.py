from sqlalchemy.ext.asyncio import create_async_engine
from src.config import Config

engine = create_async_engine(url=Config.DATABASE_URL)

