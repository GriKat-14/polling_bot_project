from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# SQLite база (для зачёта — самый простой вариант)
DATABASE_URL = "sqlite:///./polls.db"

# движок SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# фабрика сессий
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# dependency для FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()