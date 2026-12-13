from pydantic import BaseModel, Field, HttpUrl


class NavigateRequest(BaseModel):
    """Request model for navigating to a URL."""

    url: HttpUrl


class NavigateResponse(BaseModel):
    """Response model for navigation results."""

    title: str
    final_url: str
    text_snippet: str = Field(max_length=500)
