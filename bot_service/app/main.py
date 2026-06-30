from fastapi import FastAPI, status

from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        description="Bot service infrastructure API",
        version="1.0.0",
    )

    @app.get("/health", status_code=status.HTTP_200_OK, tags=["Infrastructure"])
    async def health_check() -> dict[str, str]:
        return {
            "status": "ok",
            "environment": settings.env,
            "service": settings.app_name,
        }

    return app


app = create_app()
