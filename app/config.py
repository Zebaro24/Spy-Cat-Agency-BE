from mongoengine import connect
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Spy-Cat-Agency-API"
    description: str = (
        "A management system for spy cats and their missions, "
        "with a FastAPI backend using MongoDB and a Next.js "
        "dashboard for CRUD operations."
    )
    author: str = "Zebaro (zebaro.dev)"
    version: str = "0.0.1"

    debug: bool = True

    MONGO_URI: str = "mongodb://localhost:27017/spy_cat_agency"

    API_URL: str = "https://api.thecatapi.com/v1/breeds"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()

def init_db():
    connect(host=settings.MONGO_URI)