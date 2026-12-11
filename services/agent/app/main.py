from fastapi import FastAPI
from app.config import settings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Liveness check for the agent API"""

    return {"status": "ok"}


@app.get("/")
async def root() -> dict[str, str]:
    """Service Identification"""

    return {"service": settings.app_name, "docs": "/docs"}
