from fastapi import FastAPI
from app.core.config import settings
from app.api.router import api_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description= "A backend platform for creating, managing and executing intelligent AI agents."
)


app.include_router(api_router)


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Production AI Agent Platform",
        "version": settings.APP_VERSION,
        "documentation": "/docs",
        "health": "/health"
    }

