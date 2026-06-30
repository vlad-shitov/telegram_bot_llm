import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI, status
from app.api.router import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    logger.info("Starting application startup sequence...")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    logger.info("Database tables created/verified successfully.")
    yield
    logger.info("Shutting down application...")
    await engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        description="Auth service: registration and JWT issuing",
        version="1.0.0",
        lifespan=lifespan,
    )
    app.include_router(api_router)

    @app.get("/health", status_code=status.HTTP_200_OK, tags=["Infrastructure"])
    async def health_check() -> dict[str, str]:
        return {
            "status": "ok",
            "environment": settings.env,
            "service": settings.app_name,
        }

    return app


app = create_app()
