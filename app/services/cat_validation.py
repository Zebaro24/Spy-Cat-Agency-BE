from httpx import Client
from fastapi import HTTPException

from app.models.spy_cat import SpyCat
from app.config import settings


def validate_breed(breed: str) -> bool:
    with Client(timeout=5) as client:
        response = client.get(settings.API_URL)
        response.raise_for_status()
        breeds = [b['name'].lower() for b in response.json()]
        return breed.lower() in breeds
