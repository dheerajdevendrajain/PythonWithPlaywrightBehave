#!/usr/bin/env python
"""Test script to verify HTML report generation"""
from run_tests import TestRunner
import os

print("\n=== Testing HTML Report Generation ===\n")

runner = TestRunner()

# Check if JUnit XML exists
junit_file = runner.reports_dir / "behave-report.xml"
if junit_file.exists():
    print(f"[OK] JUnit XML file found: {junit_file}")
    print(f"[OK] File size: {junit_file.stat().st_size} bytes")
else:
    print(f"[WARNING] JUnit XML file not found at: {junit_file}")
    print("[INFO] Run some tests first to generate the XML report")

# Generate HTML report
print("\n[INFO] Generating HTML report...")
result = runner.generate_html_report()

# Check if HTML report was created
html_file = runner.reports_dir / "test-report.html"
if html_file.exists():
    size = html_file.stat().st_size
    print(f"\n[SUCCESS] HTML Report created successfully!")
    print(f"[OK] File path: {html_file}")
    print(f"[OK] File size: {size} bytes")
    print(f"\n[INFO] Open the report in your browser:")
    print(f"[INFO] File: {html_file.absolute()}")
else:
    print(f"\n[ERROR] HTML Report was not created!")
    print(f"[ERROR] Expected path: {html_file}")

