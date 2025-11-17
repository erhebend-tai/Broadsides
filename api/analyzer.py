"""
Code Analysis API
Analyzes codebase to count models, functions, lines of code, and generate reports
"""
from fastapi import APIRouter
from fastapi.responses import JSONResponse, PlainTextResponse
from pathlib import Path
import os
import re
from datetime import datetime
from typing import Dict, List, Any

router = APIRouter()


class CodeAnalyzer:
    """Analyzes Python codebases for metrics and documentation"""

    def __init__(self, root_path: str = "."):
        self.root_path = Path(root_path)
        self.metrics = {
            "total_files": 0,
            "python_files": 0,
            "total_lines": 0,
            "code_lines": 0,
            "comment_lines": 0,
            "blank_lines": 0,
            "functions": 0,
            "classes": 0,
            "async_functions": 0,
            "routes": 0,
            "data_models": 0,
        }
        self.files_analyzed = []
        self.functions_found = []
        self.classes_found = []
        self.models_found = []

    def analyze(self):
        """Perform full codebase analysis"""
        for python_file in self.root_path.rglob("*.py"):
            # Skip venv and cache directories
            if any(part in python_file.parts for part in ["venv", "env", "__pycache__", ".venv"]):
                continue

            self.analyze_file(python_file)

        return self.get_results()

    def analyze_file(self, file_path: Path):
        """Analyze a single Python file"""
        self.metrics["total_files"] += 1
        self.metrics["python_files"] += 1

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                lines = f.readlines()

            file_metrics = {
                "path": str(file_path.relative_to(self.root_path)),
                "lines": len(lines),
                "code_lines": 0,
                "comment_lines": 0,
                "blank_lines": 0,
                "functions": 0,
                "classes": 0,
            }

            in_multiline_string = False
            multiline_delimiter = None

            for i, line in enumerate(lines, 1):
                stripped = line.strip()

                # Count total lines
                self.metrics["total_lines"] += 1

                # Handle multiline strings/docstrings
                if '"""' in line or "'''" in line:
                    delimiter = '"""' if '"""' in line else "'''"
                    if not in_multiline_string:
                        in_multiline_string = True
                        multiline_delimiter = delimiter
                        self.metrics["comment_lines"] += 1
                        file_metrics["comment_lines"] += 1
                        continue
                    elif delimiter == multiline_delimiter:
                        in_multiline_string = False
                        multiline_delimiter = None
                        self.metrics["comment_lines"] += 1
                        file_metrics["comment_lines"] += 1
                        continue

                if in_multiline_string:
                    self.metrics["comment_lines"] += 1
                    file_metrics["comment_lines"] += 1
                    continue

                # Blank lines
                if not stripped:
                    self.metrics["blank_lines"] += 1
                    file_metrics["blank_lines"] += 1
                    continue

                # Comment lines
                if stripped.startswith("#"):
                    self.metrics["comment_lines"] += 1
                    file_metrics["comment_lines"] += 1
                    continue

                # Code lines
                self.metrics["code_lines"] += 1
                file_metrics["code_lines"] += 1

                # Find functions
                if re.match(r"^\s*def\s+\w+", line):
                    self.metrics["functions"] += 1
                    file_metrics["functions"] += 1
                    func_name = re.search(r"def\s+(\w+)", line).group(1)
                    self.functions_found.append({
                        "name": func_name,
                        "file": str(file_path.relative_to(self.root_path)),
                        "line": i
                    })

                # Find async functions
                if re.match(r"^\s*async\s+def\s+\w+", line):
                    self.metrics["async_functions"] += 1

                # Find classes
                if re.match(r"^\s*class\s+\w+", line):
                    self.metrics["classes"] += 1
                    file_metrics["classes"] += 1
                    class_name = re.search(r"class\s+(\w+)", line).group(1)
                    self.classes_found.append({
                        "name": class_name,
                        "file": str(file_path.relative_to(self.root_path)),
                        "line": i
                    })

                    # Check if it's a data model (Pydantic, SQLAlchemy, etc.)
                    if "BaseModel" in line or "Model" in line or "Base" in line:
                        self.metrics["data_models"] += 1
                        self.models_found.append({
                            "name": class_name,
                            "file": str(file_path.relative_to(self.root_path)),
                            "line": i,
                            "type": "data_model"
                        })

                # Find FastAPI routes
                if re.search(r"@(router|app)\.(get|post|put|delete|patch)", line):
                    self.metrics["routes"] += 1

            self.files_analyzed.append(file_metrics)

        except Exception as e:
            print(f"Error analyzing {file_path}: {e}")

    def get_results(self) -> Dict[str, Any]:
        """Get analysis results"""
        return {
            "summary": self.metrics,
            "files": self.files_analyzed,
            "functions": self.functions_found,
            "classes": self.classes_found,
            "models": self.models_found,
        }

    def generate_report(self) -> str:
        """Generate a formatted text report"""
        report = []
        report.append("=" * 80)
        report.append("BROADSIDES PACKAGE MANAGER - CODE ANALYSIS REPORT")
        report.append("=" * 80)
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")

        report.append("SUMMARY METRICS")
        report.append("-" * 80)
        report.append(f"Total Files:           {self.metrics['total_files']}")
        report.append(f"Python Files:          {self.metrics['python_files']}")
        report.append(f"Total Lines:           {self.metrics['total_lines']}")
        report.append(f"  Code Lines:          {self.metrics['code_lines']}")
        report.append(f"  Comment Lines:       {self.metrics['comment_lines']}")
        report.append(f"  Blank Lines:         {self.metrics['blank_lines']}")
        report.append("")
        report.append(f"Classes:               {self.metrics['classes']}")
        report.append(f"Data Models:           {self.metrics['data_models']}")
        report.append(f"Functions:             {self.metrics['functions']}")
        report.append(f"Async Functions:       {self.metrics['async_functions']}")
        report.append(f"API Routes:            {self.metrics['routes']}")
        report.append("")

        report.append("FEATURES")
        report.append("-" * 80)
        report.append("✓ NuGet Package Manager API (v3 Protocol)")
        report.append("  - Service index endpoint")
        report.append("  - Package download by ID and version")
        report.append("  - Package listing and search")
        report.append("  - Support for Hangfire, Telerik, Radzen, Syncfusion packages")
        report.append("")
        report.append("✓ PyPI Package Manager API (PEP 503)")
        report.append("  - Simple repository index")
        report.append("  - Package file listing")
        report.append("  - Package download")
        report.append("  - Support for psycopg, SQLAlchemy, and other Python packages")
        report.append("")
        report.append("✓ Code Analysis & Reporting")
        report.append("  - Automated codebase metrics collection")
        report.append("  - Function and class detection")
        report.append("  - Data model identification")
        report.append("  - Lines of code counting")
        report.append("  - Documentation generation")
        report.append("")
        report.append("✓ RESTful API with FastAPI")
        report.append("  - Interactive API documentation (Swagger/OpenAPI)")
        report.append("  - CORS support")
        report.append("  - Health check endpoints")
        report.append("")

        if self.models_found:
            report.append("DATA MODELS")
            report.append("-" * 80)
            for model in self.models_found:
                report.append(f"  • {model['name']:<30} {model['file']}:{model['line']}")
            report.append("")

        if self.functions_found:
            report.append("FUNCTIONS")
            report.append("-" * 80)
            for func in self.functions_found[:20]:  # Limit to first 20
                report.append(f"  • {func['name']:<30} {func['file']}:{func['line']}")
            if len(self.functions_found) > 20:
                report.append(f"  ... and {len(self.functions_found) - 20} more")
            report.append("")

        if self.classes_found:
            report.append("CLASSES")
            report.append("-" * 80)
            for cls in self.classes_found:
                report.append(f"  • {cls['name']:<30} {cls['file']}:{cls['line']}")
            report.append("")

        report.append("FILES ANALYZED")
        report.append("-" * 80)
        for file_info in self.files_analyzed:
            report.append(f"  {file_info['path']:<50} {file_info['lines']:>6} lines")
        report.append("")

        report.append("=" * 80)
        report.append("END OF REPORT")
        report.append("=" * 80)

        return "\n".join(report)


@router.get("/metrics")
async def get_metrics():
    """
    Get codebase metrics including:
    - Total files, lines of code
    - Number of functions, classes, data models
    - Code/comment/blank line breakdown
    """
    analyzer = CodeAnalyzer()
    results = analyzer.analyze()

    return JSONResponse(content=results)


@router.get("/report", response_class=PlainTextResponse)
async def get_report():
    """
    Generate a comprehensive analysis report

    Returns a formatted text report with:
    - Summary metrics
    - Feature list
    - Data models, functions, and classes
    - Files analyzed
    """
    analyzer = CodeAnalyzer()
    analyzer.analyze()
    report = analyzer.generate_report()

    return PlainTextResponse(content=report)


@router.get("/summary")
async def get_summary():
    """Get a quick summary of codebase metrics"""
    analyzer = CodeAnalyzer()
    results = analyzer.analyze()

    return {
        "lines_of_code": results["summary"]["code_lines"],
        "total_lines": results["summary"]["total_lines"],
        "files": results["summary"]["python_files"],
        "functions": results["summary"]["functions"],
        "classes": results["summary"]["classes"],
        "data_models": results["summary"]["data_models"],
        "api_routes": results["summary"]["routes"],
    }
