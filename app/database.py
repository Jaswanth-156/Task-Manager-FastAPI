from sqlalchemy import create_engine, false
from sqlalchemy.orm import sessionmaker,declarative_base

database_url="sqlite:///./task_manager.db"

engine = create_engine(
    database_url,
    connect_args={"check_same_thread":False}
)

sessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()
    