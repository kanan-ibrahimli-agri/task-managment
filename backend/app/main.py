from fastapi import FastAPI

from app.core.config import APP_NAME
from app.routers.root import router as root_router
from app.routers.health import router as health_router

from app.models.user import User
from app.db.database import Base, engine

from app.routers.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title=APP_NAME)

app.include_router(root_router)
app.include_router(health_router)
app.include_router(auth_router)