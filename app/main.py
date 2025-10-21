from fastapi import FastAPI

from app.api import api_router
from app.core.config import get_settings
from app.core.logging import setup_logging


settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)


@app.on_event("startup")
async def on_startup() -> None:
    setup_logging(level=settings.LOG_LEVEL)
    app.state.startup_complete = True


@app.on_event("shutdown")
async def on_shutdown() -> None:
    pass


# Include API routers
app.include_router(api_router)
