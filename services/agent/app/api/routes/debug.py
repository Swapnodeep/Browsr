"""Debug endpoint that ties security allowlist and browser navigation manager."""

from app.config import settings
from app.schemas.debug import NavigateRequest, NavigateResponse
from app.schemas.snapshot import PageSnapshotResponse
from app.security.allowlist import assert_url_allowed
from fastapi import APIRouter, Query, Request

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


@router.get("/snapshot", response_model=PageSnapshotResponse)
async def debug_snapshot(
    request: Request,
    url: str = Query(..., description="Allowlisted URL to observe"),
    persist: bool = Query(
        False,
        description="When true, also write PNG under services/agent/data/snapshots/",
    ),
) -> PageSnapshotResponse:
    """Page observation: interactable refs, snapshot text, and optional screenshot file."""
    assert_url_allowed(url, settings.allowlist_path)
    manager = request.app.state.browser_manager
    result = await manager.capture_page_snapshot(url, persist=persist)
    return PageSnapshotResponse(**result)
