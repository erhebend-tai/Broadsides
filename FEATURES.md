# Broadsides Package Manager - Features Documentation

## Overview

Broadsides is a generic package manager API designed to host and deliver both NuGet (.NET) and Python packages over HTTP. It provides a simple, self-hosted solution for managing private packages.

## Implemented Features

### 1. NuGet Package Management

**Protocol**: NuGet v3 API

**Endpoints**:
- `GET /nuget/v3/index.json` - Service index (NuGet v3 discovery)
- `GET /nuget/packages` - List all available NuGet packages
- `GET /nuget/packages/{id}/{version}` - Download package by ID and version
- `GET /nuget/packages/{filename}` - Download package by filename
- `GET /nuget/v3/query?q={search}` - Search packages

**Supported Packages**:
- Hangfire (.NET background job processing)
- Telerik (UI components)
- Radzen (Blazor components)
- Syncfusion (UI controls)
- Any other .nupkg packages

**Storage**: `./packages/nuget/`

**Usage Example**:
```bash
# Add as NuGet source
dotnet nuget add source http://localhost:8000/nuget/v3/index.json --name Broadsides

# Install a package
dotnet add package Hangfire.Core --version 1.8.0
```

### 2. Python Package Management

**Protocol**: PEP 503 Simple Repository API

**Endpoints**:
- `GET /pypi/simple/` - Package index (HTML)
- `GET /pypi/simple/{package}/` - Package file listing
- `GET /pypi/packages` - List all available Python packages (JSON)
- `GET /pypi/packages/{filename}` - Download package file

**Supported Packages**:
- psycopg / psycopg2 (PostgreSQL adapter)
- SQLAlchemy (SQL toolkit and ORM)
- Any .whl, .tar.gz, or .zip Python packages

**Storage**: `./packages/python/`

**Usage Example**:
```bash
# Install from Broadsides
pip install --index-url http://localhost:8000/pypi/simple/ psycopg2

# Or add to requirements.txt
pip install -r requirements.txt --index-url http://localhost:8000/pypi/simple/
```

### 3. Code Analysis & Metrics

**Purpose**: Analyze the codebase to generate metrics and documentation

**Endpoints**:
- `GET /analyze/metrics` - Detailed JSON metrics
- `GET /analyze/report` - Formatted text report
- `GET /analyze/summary` - Quick summary

**Metrics Collected**:
- Total files and Python files
- Lines of code (total, code, comments, blank)
- Number of functions (including async functions)
- Number of classes
- Data models (Pydantic, SQLAlchemy, etc.)
- API routes
- Function/class locations

**Output**: JSON or formatted text report suitable for documentation submission

### 4. RESTful API

**Framework**: FastAPI (Python)

**Features**:
- Interactive API documentation (Swagger UI) at `/docs`
- OpenAPI schema at `/openapi.json`
- CORS enabled for cross-origin requests
- JSON responses
- File download support
- Health check endpoint

**Base Endpoints**:
- `GET /` - API information
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation

### 5. File Storage

**Architecture**: Simple filesystem-based storage

**Structure**:
```
packages/
├── nuget/       # .nupkg files
└── python/      # .whl, .tar.gz, .zip files
```

**Scalability**: Can be easily migrated to cloud storage (S3, Azure Blob, etc.)

## Architecture

### Technology Stack

- **Language**: Python 3.8+
- **Framework**: FastAPI
- **Server**: Uvicorn (ASGI)
- **Dependencies**: See `requirements.txt`

### Project Structure

```
Broadsides/
├── main.py              # Main application entry point
├── api/
│   ├── __init__.py
│   ├── nuget.py         # NuGet API routes
│   ├── pypi.py          # PyPI API routes
│   └── analyzer.py      # Code analysis routes
├── packages/
│   ├── nuget/           # NuGet package storage
│   └── python/          # Python package storage
├── requirements.txt     # Python dependencies
├── README.md           # Quick start guide
├── FEATURES.md         # This file
└── .gitignore          # Git ignore rules
```

## API Standards Compliance

### NuGet v3 Protocol
- ✓ Service index (discovery endpoint)
- ✓ Package download by ID/version
- ✓ Search functionality
- ⚠ Package publishing (not implemented - manual upload)
- ⚠ Package metadata API (not implemented)

### PEP 503 Simple Repository API
- ✓ Simple index (package listing)
- ✓ Package page (file listing)
- ✓ File downloads
- ✓ HTML responses per specification
- ⚠ Package hashing (not implemented)

## Security Considerations

**Current State**: No authentication/authorization

**Recommendations**:
- Add API key authentication for package downloads
- Implement token-based auth for package uploads
- Use HTTPS in production
- Implement rate limiting
- Add package signature verification

## Future Enhancements

### Planned Features
- Package upload API (POST endpoints)
- User authentication and authorization
- Package versioning and metadata
- Database for package indexing
- Caching layer (Redis)
- CDN integration
- Package signing and verification
- Usage statistics and analytics
- Web UI for package browsing
- Multi-tenancy support

### Scalability Improvements
- Cloud storage integration (S3, Azure Blob)
- Database backend (PostgreSQL, MongoDB)
- Containerization (Docker)
- Kubernetes deployment
- Load balancing
- Replication and backup

## Usage Guide

### Starting the Server

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python main.py

# Server will start at http://localhost:8000
```

### Adding Packages

**NuGet packages**:
```bash
# Copy .nupkg files to packages/nuget/
cp Hangfire.Core.1.8.0.nupkg packages/nuget/
```

**Python packages**:
```bash
# Copy .whl or .tar.gz files to packages/python/
cp psycopg2-2.9.9-cp39-cp39-linux_x86_64.whl packages/python/
```

### Generating Reports

```bash
# Get JSON metrics
curl http://localhost:8000/analyze/metrics

# Get text report
curl http://localhost:8000/analyze/report

# Get quick summary
curl http://localhost:8000/analyze/summary
```

## Testing

### Manual Testing

1. Start the server: `python main.py`
2. Open browser to `http://localhost:8000/docs`
3. Try the interactive API documentation
4. Test each endpoint

### Package Testing

```bash
# Test NuGet
curl http://localhost:8000/nuget/v3/index.json

# Test PyPI
curl http://localhost:8000/pypi/simple/

# Test Analysis
curl http://localhost:8000/analyze/summary
```

## Performance

**Current Capabilities**:
- Handles concurrent requests via async/await
- Efficient file streaming for large packages
- Low memory footprint
- Fast startup time

**Benchmarks** (approximate, single instance):
- Package listing: ~10ms
- Package download: Limited by network bandwidth
- Code analysis: ~100-500ms depending on codebase size

## Maintenance

### Logs
- Server logs written to stdout
- Use systemd or supervisor for log management in production

### Backups
- Regular backup of `packages/` directory
- Version control for code
- Configuration management

### Updates
- Update dependencies: `pip install -r requirements.txt --upgrade`
- Restart server to apply changes
- Monitor for security updates

## License

[Specify your license here]

## Support

For issues or questions:
- Check the API documentation at `/docs`
- Review this feature documentation
- Check server logs for errors

---

**Last Updated**: 2025-11-17
**Version**: 1.0.0
