"""
PyPI Package API
Implements PEP 503 Simple Repository API for Python packages
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from pathlib import Path
import os

router = APIRouter()

PYTHON_PACKAGES_DIR = Path("packages/python")


@router.get("/simple/", response_class=HTMLResponse)
async def pypi_simple_index():
    """
    PyPI Simple API Index
    Lists all available packages
    """
    packages = set()

    if PYTHON_PACKAGES_DIR.exists():
        for package_file in PYTHON_PACKAGES_DIR.glob("*"):
            if package_file.suffix in [".whl", ".gz", ".zip"]:
                # Extract package name from filename
                # Format: package_name-version-...
                package_name = package_file.name.split("-")[0]
                packages.add(package_name)

    # Generate HTML response per PEP 503
    html = "<!DOCTYPE html>\n<html>\n<head><title>Simple Index</title></head>\n<body>\n"
    html += "<h1>Simple Index</h1>\n"

    for package in sorted(packages):
        html += f'<a href="/pypi/simple/{package}/">{package}</a><br/>\n'

    html += "</body>\n</html>"

    return HTMLResponse(content=html)


@router.get("/simple/{package_name}/", response_class=HTMLResponse)
async def pypi_package_files(package_name: str):
    """
    PyPI Simple API Package Files
    Lists all versions/files for a specific package
    """
    files = []

    if PYTHON_PACKAGES_DIR.exists():
        # Find all files matching the package name
        for package_file in PYTHON_PACKAGES_DIR.glob(f"{package_name}-*"):
            if package_file.suffix in [".whl", ".gz", ".zip"]:
                files.append(package_file.name)

    if not files:
        raise HTTPException(
            status_code=404,
            detail=f"Package {package_name} not found"
        )

    # Generate HTML response per PEP 503
    html = "<!DOCTYPE html>\n<html>\n<head><title>Links for {}</title></head>\n<body>\n".format(package_name)
    html += f"<h1>Links for {package_name}</h1>\n"

    for filename in sorted(files):
        html += f'<a href="/pypi/packages/{filename}">{filename}</a><br/>\n'

    html += "</body>\n</html>"

    return HTMLResponse(content=html)


@router.get("/packages")
async def list_python_packages():
    """List all available Python packages"""
    packages = []

    if PYTHON_PACKAGES_DIR.exists():
        for package_file in PYTHON_PACKAGES_DIR.glob("*"):
            if package_file.suffix in [".whl", ".gz", ".zip"]:
                packages.append({
                    "filename": package_file.name,
                    "size": package_file.stat().st_size,
                    "path": f"/pypi/packages/{package_file.name}"
                })

    return {
        "count": len(packages),
        "packages": packages
    }


@router.get("/packages/{filename}")
async def download_python_package(filename: str):
    """
    Download a Python package file

    Supports .whl, .tar.gz, .zip formats
    """
    package_path = PYTHON_PACKAGES_DIR / filename

    if not package_path.exists():
        raise HTTPException(status_code=404, detail=f"Package {filename} not found")

    # Determine media type based on extension
    media_type = "application/octet-stream"
    if filename.endswith(".whl"):
        media_type = "application/zip"
    elif filename.endswith(".tar.gz"):
        media_type = "application/gzip"

    return FileResponse(
        path=package_path,
        media_type=media_type,
        filename=filename
    )
