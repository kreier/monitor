"""FastAPI application entry point for monitor."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from monitor import __version__
from monitor.config import load_settings
from monitor.db.schema import init_db
from monitor.web.routes import router as web_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Initialize host directories and SQLite database on startup."""
    settings = load_settings()
    settings.ensure_directories()
    init_db(settings.db_path)
    app.state.settings = settings
    yield


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="monitor",
        version=__version__,
        description="Self-hosted daily email and public API monitor.",
        lifespan=lifespan,
    )

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "version": __version__}

    app.include_router(web_router)
    return app


app = create_app()
