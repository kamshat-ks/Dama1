from fastapi import FastAPI

import fastapi_app.models as models
import fastapi_app.database as database
from fastapi_app.auth import router as auth_router
from fastapi_app.notice import router as notice_router

# Создаем таблицы в базе данных
models.Base.metadata.create_all(bind=database.engine)

# Инициализация приложения
app = FastAPI(title="FastAPI Notes Project")

# Подключаем роутеры
app.include_router(auth_router)
app.include_router(notice_router)


