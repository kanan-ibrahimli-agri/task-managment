from fastapi import FastAPI

from app.core.config import APP_NAME
from app.routers.root import router as root_router
from app.routers.health import router as health_router

app = FastAPI(title=APP_NAME)

app.include_router(root_router)
app.include_router(health_router)