# Broadsides Package Manager

A generic package manager API for hosting and delivering NuGet and Python packages.

## Features

- **NuGet Package Hosting**: Serve .NET packages (Hangfire, Telerik, Radzen, Syncfusion, etc.)
- **Python Package Hosting**: Serve Python packages (psycopg, SQLAlchemy, etc.)
- **RESTful API**: Simple HTTP-based package delivery
- **Code Analysis**: Built-in tools to analyze codebase metrics
- **Documentation Generation**: Automatic report generation

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python main.py

# Access API at http://localhost:8000
# API docs at http://localhost:8000/docs
```

## API Endpoints

### Package Manager
- `GET /nuget/v3/index.json` - NuGet service index
- `GET /nuget/packages/{id}/{version}` - Download NuGet package
- `GET /pypi/simple/` - PyPI simple index
- `GET /pypi/simple/{package}/` - Package files list
- `GET /pypi/packages/{filename}` - Download Python package

### Code Analysis
- `GET /analyze/metrics` - Get codebase metrics
- `GET /analyze/report` - Generate analysis report

## Package Storage

Packages are stored in:
- `./packages/nuget/` - NuGet packages (.nupkg)
- `./packages/python/` - Python packages (.whl, .tar.gz)
