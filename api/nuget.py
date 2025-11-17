"""
NuGet Package API
Implements NuGet v3 protocol for package hosting
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from pathlib import Path
import os

router = APIRouter()

NUGET_PACKAGES_DIR = Path("packages/nuget")


@router.get("/v3/index.json")
async def nuget_service_index():
    """
    NuGet v3 Service Index
    Returns the service endpoints for NuGet protocol
    """
    base_url = "http://localhost:8000/nuget"

    return {
        "version": "3.0.0",
        "resources": [
            {
                "@id": f"{base_url}/v3/registration/",
                "@type": "RegistrationsBaseUrl/3.0.0",
                "comment": "Package registrations"
            },
            {
                "@id": f"{base_url}/v3/package/",
                "@type": "PackageBaseAddress/3.0.0",
                "comment": "Package download"
            },
            {
                "@id": f"{base_url}/v3/query",
                "@type": "SearchQueryService/3.0.0",
                "comment": "Package search"
            }
        ]
    }


@router.get("/packages")
async def list_nuget_packages():
    """List all available NuGet packages"""
    packages = []

    if NUGET_PACKAGES_DIR.exists():
        for package_file in NUGET_PACKAGES_DIR.glob("*.nupkg"):
            packages.append({
                "filename": package_file.name,
                "size": package_file.stat().st_size,
                "path": f"/nuget/packages/{package_file.name}"
            })

    return {
        "count": len(packages),
        "packages": packages
    }


@router.get("/packages/{package_id}/{version}")
async def download_nuget_package(package_id: str, version: str):
    """
    Download a specific NuGet package

    Example: /nuget/packages/Hangfire.Core/1.8.0
    """
    # NuGet package naming: {id}.{version}.nupkg
    package_filename = f"{package_id}.{version}.nupkg"
    package_path = NUGET_PACKAGES_DIR / package_filename

    if not package_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Package {package_id} version {version} not found"
        )

    return FileResponse(
        path=package_path,
        media_type="application/octet-stream",
        filename=package_filename
    )


@router.get("/packages/{filename}")
async def download_nuget_package_by_filename(filename: str):
    """
    Download NuGet package by filename

    Example: /nuget/packages/Hangfire.Core.1.8.0.nupkg
    """
    if not filename.endswith(".nupkg"):
        raise HTTPException(status_code=400, detail="Invalid package filename")

    package_path = NUGET_PACKAGES_DIR / filename

    if not package_path.exists():
        raise HTTPException(status_code=404, detail=f"Package {filename} not found")

    return FileResponse(
        path=package_path,
        media_type="application/octet-stream",
        filename=filename
    )


@router.get("/v3/query")
async def search_nuget_packages(q: str = ""):
    """
    Search NuGet packages
    """
    packages = []

    if NUGET_PACKAGES_DIR.exists():
        for package_file in NUGET_PACKAGES_DIR.glob("*.nupkg"):
            if q.lower() in package_file.name.lower() or not q:
                packages.append({
                    "id": package_file.stem.rsplit(".", 1)[0],
                    "version": package_file.stem.rsplit(".", 1)[-1] if "." in package_file.stem else "unknown",
                    "description": f"NuGet package: {package_file.name}"
                })

    return {
        "totalHits": len(packages),
        "data": packages
    }
