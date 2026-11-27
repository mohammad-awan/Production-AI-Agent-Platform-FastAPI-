# Production AI Agent Platform

A backend platform for creating, managing and executing
intelligent AI agents with tools and automated workflows.

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Pytest

## Current Development Phase

Phase 01 - Foundation and Configuration

## Implemented Features

- Modular backend architecture
- Environment configuration
- PostgreSQL connection setup
- Health check endpoint
- Swagger API documentation
- Basic automated tests

## Installation

Create and activate a Python virtual environment.

Install dependencies:

    pip install -r requirements.txt

Copy .env.example to .env and configure PostgreSQL.

## Run Application

    python -m uvicorn app.main:app --reload

## Run Tests

    python -m pytest -v

## API Endpoints

- GET /
- GET /health
- GET /docs
- GET /redoc

## Upcoming Phase

Phase 02 - Database and Migrations