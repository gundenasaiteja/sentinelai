
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.incidents import router as incidents_router


app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "Autonomous Production Incident Investigation "
        "and Safe Remediation Platform"
    ),
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

# Register API routers
app.include_router(incidents_router)


# Frontend development origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "status": "online",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "sentinelai-backend",
        "version": settings.APP_VERSION,
    }
