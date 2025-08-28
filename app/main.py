from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.spy_cat import router as spy_cat_router
from app.routes.mission import router as mission_router
from app.config import settings, init_db

init_db()

app = FastAPI(
    title=settings.app_name,
    description=settings.description,
    version=settings.version,
    debug=settings.debug,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(spy_cat_router)
app.include_router(mission_router)
