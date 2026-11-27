from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.engine import make_url

from config import DATABASE_URL

engine_kwargs = {}
if DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False, "timeout": 30}

engine = create_async_engine(DATABASE_URL, **engine_kwargs)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

sqlite_path = make_url(DATABASE_URL).database
if sqlite_path:
    from pathlib import Path
    Path(sqlite_path).expanduser().resolve().parent.mkdir(parents=True, exist_ok=True)

async def init_db():
    from models import Base
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

        def migrate(db_conn):
            if DATABASE_URL.startswith("sqlite"):
                db_conn.exec_driver_sql("PRAGMA journal_mode=WAL")
                db_conn.exec_driver_sql("PRAGMA busy_timeout=30000")
                columns = db_conn.exec_driver_sql("PRAGMA table_info(users)").fetchall()
                if columns and not any(row[1] == "language" for row in columns):
                    db_conn.exec_driver_sql("ALTER TABLE users ADD COLUMN language VARCHAR(10) DEFAULT ''")

        await conn.run_sync(migrate)
