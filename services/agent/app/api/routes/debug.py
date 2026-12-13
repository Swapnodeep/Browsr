"""Debug endpoint that ties security allowlist and browser navigation manager."""

from fastapi import APIRouter, Request
from app.config import settings
from app.schemas.debug import NavigateRequest, NavigateResponse
from app.security.allowlist import assert_url_allowed

router = APIRouter(prefix="/debug", tags=["debug"])


@router.post("/navigate", response_model=NavigateResponse)
async def debug_navigate(body: NavigateRequest, request: Request) -> NavigateResponse:
    """Smoke-test endpoint to verify allowlisted navigation and page metadata."""

    url = str(body.url)
    assert_url_allowed(
        url, settings.allowlist_path
    )  # security check - returns 403 if not allowed

    manager = request.app.state.browser_manager

    result = await manager.navigate_and_extract(url)
    return NavigateResponse(**result)
