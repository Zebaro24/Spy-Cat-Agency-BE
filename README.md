# Spy-Cat-Agency-Backend (API)

Frontend: [Spy-Cat-Agency-FE](https://github.com/Zebaro24/Spy-Cat-Agency-FE)

## Overview

RESTful API for managing Spy Cats, Missions, and Targets. The API validates cat breeds against TheCatAPI, enforces
business rules (one active mission per cat, 1–3 targets per mission, frozen notes on completed targets), and persists
data in MongoDB.

## Tech Stack

- Python (FastAPI)
- MongoDB (MongoDB 7)
- MongoEngine
- Pydantic
- Docker / Docker Compose

## Features

- Spy Cats CRUD
- Create missions with targets in a single request
- Assign a cat to a mission (one active mission per cat)
- Update target notes/complete with frozen-notes rule
- Auto-complete mission when all targets are complete
- Breed validation via TheCatAPI
- OpenAPI docs (Swagger/Redoc)

## Requirements

- Python 3.11+
- Docker and Docker Compose
- MongoDB (if running locally without Docker)
- Optional: TheCatAPI API key

## Quick Start (Docker)

1) Build and run:

```shell script
docker compose -f docker/docker-compose.yml up --build
```

2) API will be available at:

- Swagger: http://localhost:8000/docs
- Redoc: http://localhost:8000/redoc

## API Summary

### Spy Cats

- POST /cats
    - Create a cat: name, years_of_experience, breed, salary
    - Breed is validated against TheCatAPI
- GET /cats
    - List cats
- GET /cats/{id}
    - Get a single cat
- PATCH /cats/{id}
    - Update salary only
- DELETE /cats/{id}
    - Delete a cat

Example request:

```json
{
  "name": "Whisker Bond",
  "years_of_experience": 5,
  "breed": "Siamese",
  "salary": 5000
}
```

### Missions / Targets

- POST /missions
    - Create mission with targets in one request
    - Targets: 1 to 3 items; each target has name, country, notes (optional), complete (optional)
- GET /missions
    - List missions
- GET /missions/{id}
    - Get a single mission
- DELETE /missions/{id}
    - Delete mission; forbidden if already assigned to a cat
- PATCH /missions/{id}/assign
    - Assign a cat: { "cat_id": "<cat-id>" }
    - Enforces: one active mission per cat
- PATCH /missions/{id}/targets/{index}
    - Update target notes and/or complete flag
    - Notes cannot be updated if the target or the mission is complete
    - If all targets become complete, the mission is auto-marked complete

Create mission example:

```json
{
  "cat": "<id>",
  "targets": [
    {
      "name": "Target A",
      "country": "FR",
      "notes": "Cafe sweep",
      "complete": false
    }
  ],
  "complete": false
}
```

Update target example:

```json
{
  "notes": "Updated note after surveillance",
  "complete": true
}
```

### Business Rules

- A cat can have only one active mission at a time
- A mission must have 1–3 targets
- Targets are unique to a mission (embedded)
- Notes are frozen for:
    - completed targets
    - completed mission
- A mission cannot be deleted if assigned to a cat
- Completing all targets auto-completes the mission

### Validation & Error Handling

- 400/422: invalid payloads or business rule violations
- 404: entity not found
- TheCatAPI failures:
    - Graceful 422 with validation message
    - Timeouts handled with a clear error response

### OpenAPI Schema

- Swagger UI: /docs
- Redoc: /redoc
- JSON: /openapi.json

## Postman Collection

Add the collection link here:

- Postman Collection: <https://www.postman.com/zebaro/work/collection/aotq3a0/spy-cat-agency-collection>

## Scripts

```shell script
# Lint/format (examples, adjust to your setup)
ruff check .
ruff format .
pytest -q
```

## License

MIT (or your preferred license)