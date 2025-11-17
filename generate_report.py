#!/usr/bin/env python3
"""
Standalone script to generate code analysis report
Can be run without starting the API server
"""
import sys
from pathlib import Path

# Add the current directory to the path
sys.path.insert(0, str(Path(__file__).parent))

from api.analyzer import CodeAnalyzer


def main():
    """Generate and print code analysis report"""
    print("Analyzing Broadsides codebase...")
    print()

    analyzer = CodeAnalyzer(root_path=".")
    analyzer.analyze()

    # Generate and print report
    report = analyzer.generate_report()
    print(report)

    # Save to file
    output_file = "CODE_ANALYSIS_REPORT.txt"
    with open(output_file, "w") as f:
        f.write(report)

    print()
    print(f"Report saved to: {output_file}")


if __name__ == "__main__":
    main()
