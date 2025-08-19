from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from fastapi_app.database import SessionLocal

#Указываем тип дб
SQL_DATABASE = "sqlite:///sm56.db"

#Создаем движок
engine = create_engine(SQL_DATABASE)

#Создаем сессию что бы хранить данные
SessionLocal = sessionmaker(bind=engine)

#Создаем полнаценную базу
Base = declarative_base()

#Функция для подключения к дб
def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

