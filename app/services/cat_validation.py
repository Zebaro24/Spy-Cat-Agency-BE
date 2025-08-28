from httpx import Client

from app.config import settings


def validate_breed(breed: str) -> bool:
    with Client(timeout=5) as client:
        response = client.get(settings.API_URL)
        response.raise_for_status()
        breeds = [b['name'].lower() for b in response.json()]
        return breed.lower() in breeds
