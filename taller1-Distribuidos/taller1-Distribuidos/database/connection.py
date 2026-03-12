# database/connection.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session

# 🔹 URL de conexión SQLite
DATABASE_URL = "sqlite:///./pmic.db"

# 🔹 Engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Necesario para concurrencia con SQLite
)

# 🔹 Session Factory
SessionLocal = scoped_session(
    sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )
)

# 🔹 Base para los modelos ORM
Base = declarative_base()