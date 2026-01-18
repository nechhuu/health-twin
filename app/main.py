"""FastAPI main application."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
import os

from app.config import settings
from app.db.session import init_db
from app.api.v1.endpoints import patients, measurements, trauma, fhir


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events."""
    # Startup
    print("Initializing database...")
    await init_db()
    print("Database initialized.")
    yield
    # Shutdown
    print("Shutting down...")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(
    patients.router,
    prefix="/api/v1/patients",
    tags=["patients"]
)

app.include_router(
    measurements.router,
    prefix="/api/v1/measurements",
    tags=["measurements"]
)

app.include_router(
    trauma.router,
    prefix="/api/v1/trauma",
    tags=["trauma"]
)

app.include_router(
    fhir.router,
    prefix="/api/v1/fhir",
    tags=["fhir"]
)

# Mount static files
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")


@app.get("/")
async def root():
    """Root endpoint - serve index.html."""
    frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
    index_file = os.path.join(frontend_path, "index.html")

    if os.path.exists(index_file):
        return FileResponse(index_file)
    else:
        return {
            "message": "Trauma Digital Twin API",
            "version": settings.APP_VERSION,
            "docs": "/docs"
        }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=settings.DEBUG)
