"""
Broadsides Package Manager - Main API Server
"""
import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import os
from pathlib import Path

from api.nuget import router as nuget_router
from api.pypi import router as pypi_router
from api.analyzer import router as analyzer_router

# Create FastAPI app
app = FastAPI(
    title="Broadsides Package Manager",
    description="Generic package manager for NuGet and Python packages",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(nuget_router, prefix="/nuget", tags=["NuGet"])
app.include_router(pypi_router, prefix="/pypi", tags=["PyPI"])
app.include_router(analyzer_router, prefix="/analyze", tags=["Code Analysis"])

# Create package directories
PACKAGE_DIRS = [
    "packages/nuget",
    "packages/python"
]

for directory in PACKAGE_DIRS:
    Path(directory).mkdir(parents=True, exist_ok=True)


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "Broadsides Package Manager",
        "version": "1.0.0",
        "endpoints": {
            "nuget": "/nuget/v3/index.json",
            "pypi": "/pypi/simple/",
            "analysis": "/analyze/metrics",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
