import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app


@pytest.mark.asyncio
async def test_app_startup_lifespan_sets_state() -> None:
    transport = ASGITransport(app=app, lifespan="on")
    async with AsyncClient(transport=transport, base_url="http://test"):
        assert getattr(app.state, "startup_complete", False) is True
