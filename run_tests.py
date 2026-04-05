#!/usr/bin/env python
"""
Test Runner script for Behave automation tests with Allure reporting
Usage:
    python run_tests.py --tags RegisterUser  # Run specific tag
    python run_tests.py --dry-run            # Dry run mode
    python run_tests.py --allure             # Generate Allure report
"""

import subprocess
import sys
import os
import argparse
from pathlib import Path


class TestRunner:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.features_dir = self.project_root / "features"
        self.reports_dir = self.project_root / "reports"
        self.allure_results_dir = self.reports_dir / "allure-results"
        
        # Create necessary directories
        try:
            os.makedirs(self.reports_dir, exist_ok=True)
            os.makedirs(self.allure_results_dir, exist_ok=True)
            os.makedirs(self.reports_dir / "screenshots", exist_ok=True)
        except PermissionError as e:
            print(f"[ERROR] Permission denied when creating directories: {e}")
            print(f"   Please ensure you have write permissions to the reports directory.")
            sys.exit(1)
        except Exception as e:
            print(f"[ERROR] Error creating directories: {e}")
            sys.exit(1)

    def run_behave(self, tags=None, dry_run=False, headless=False, specific_feature=None):
        """
        Run Behave tests with specified options
        
        Args:
            tags: Specific tags to run (e.g., "@RegisterUser")
            dry_run: Run in dry mode without executing
            headless: Run browser in headless mode
            specific_feature: Run specific feature file
        """
        cmd = ["behave"]
        
        # Add feature file or directory
        if specific_feature:
            cmd.append(str(self.features_dir / specific_feature))
        else:
            cmd.append(str(self.features_dir))
        
        # Add pretty formatter with output to file
        cmd.extend([
            "-f", "pretty",
            "-o", str(self.reports_dir / "behave-pretty.txt"),
            "--no-timings",
            "--no-skipped"
        ])
        
        # Add tags if specified
        if tags:
            cmd.extend(["-t", tags])
        
        # Add dry run if specified
        if dry_run:
            cmd.append("--dry-run")
        
        # Add Allure formatter with output directory
        cmd.extend([
            "-f", "allure_behave.formatter:AllureFormatter",
            "-o", str(self.allure_results_dir)
        ])
        
        # Set headless mode via environment variable
        env = os.environ.copy()
        env["HEADLESS"] = "true" if headless else "false"
        
        print(f"\n{'='*70}")
        print(f"Running Behave Tests")
        print(f"{'='*70}")
        print(f"Command: {' '.join(cmd)}\n")
        
        try:
            result = subprocess.run(cmd, env=env, cwd=str(self.project_root))
            return result.returncode
        except Exception as e:
            print(f"Error running Behave: {e}")
            return 1

    def generate_html_report(self):
        """Generate HTML report from test results"""
        print(f"\n{'='*70}")
        print(f"Generating HTML Test Report")
        print(f"{'='*70}\n")
        
        html_report_path = self.reports_dir / "test-report.html"
        
        try:
            # Read the JUnit XML report
            junit_file = self.reports_dir / "behave-report.xml"
            if not junit_file.exists():
                print("[WARNING] JUnit report not found. Skipping HTML report generation.")
                return 1
            
            # Generate a simple HTML report from the results
            html_content = self._generate_html_from_junit(junit_file)
            
            with open(html_report_path, "w", encoding="utf-8") as f:
                f.write(html_content)
            
            print(f"[OK] HTML report generated at: {html_report_path}")
            return 0
        except Exception as e:
            print(f"[ERROR] Error generating HTML report: {e}")
            return 1
    
    def _generate_html_from_junit(self, junit_file):
        """Generate HTML report from JUnit XML file"""
        import xml.etree.ElementTree as ET
        
        tree = ET.parse(junit_file)
        root = tree.getroot()
        
        # Extract test information
        testsuites = root.findall('.//testsuite')
        
        total_tests = 0
        passed_tests = 0
        failed_tests = 0
        skipped_tests = 0
        
        test_details = []
        
        for testsuite in testsuites:
            for testcase in testsuite.findall('testcase'):
                total_tests += 1
                classname = testcase.get('classname', 'Unknown')
                name = testcase.get('name', 'Unknown')
                time = testcase.get('time', '0')
                
                failure = testcase.find('failure')
                skipped = testcase.find('skipped')
                
                if failure is not None:
                    failed_tests += 1
                    status = "FAILED"
                    message = failure.text or "No error message"
                elif skipped is not None:
                    skipped_tests += 1
                    status = "SKIPPED"
                    message = skipped.text or "Test skipped"
                else:
                    passed_tests += 1
                    status = "PASSED"
                    message = "Test passed successfully"
                
                test_details.append({
                    'classname': classname,
                    'name': name,
                    'time': time,
                    'status': status,
                    'message': message
                })
        
        # Generate HTML
        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Test Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f5f5f5; padding: 20px; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); padding: 30px; }}
        
        header {{ border-bottom: 3px solid #333; margin-bottom: 30px; padding-bottom: 20px; }}
        h1 {{ color: #333; font-size: 2.5em; margin-bottom: 10px; }}
        .timestamp {{ color: #666; font-size: 0.9em; }}
        
        .summary {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin-bottom: 30px; }}
        .summary-card {{ background: #f9f9f9; padding: 20px; border-radius: 6px; border-left: 4px solid #007bff; text-align: center; }}
        .summary-card.passed {{ border-left-color: #28a745; }}
        .summary-card.failed {{ border-left-color: #dc3545; }}
        .summary-card.skipped {{ border-left-color: #ffc107; }}
        .summary-card.total {{ border-left-color: #007bff; }}
        
        .summary-card h3 {{ color: #666; font-size: 0.85em; text-transform: uppercase; margin-bottom: 10px; }}
        .summary-card .value {{ font-size: 2em; font-weight: bold; }}
        
        .passed .value {{ color: #28a745; }}
        .failed .value {{ color: #dc3545; }}
        .skipped .value {{ color: #ffc107; }}
        .total .value {{ color: #007bff; }}
        
        .test-results {{ margin-top: 30px; }}
        .test-results h2 {{ color: #333; margin-bottom: 20px; font-size: 1.5em; }}
        
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        table th {{ background: #f9f9f9; padding: 12px; text-align: left; font-weight: 600; color: #333; border-bottom: 2px solid #ddd; }}
        table td {{ padding: 12px; border-bottom: 1px solid #eee; }}
        table tr:hover {{ background: #f9f9f9; }}
        
        .status-badge {{ display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 0.85em; font-weight: 600; }}
        .status-passed {{ background: #d4edda; color: #155724; }}
        .status-failed {{ background: #f8d7da; color: #721c24; }}
        .status-skipped {{ background: #fff3cd; color: #856404; }}
        
        .test-time {{ color: #666; font-size: 0.9em; }}
        
        .footer {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; color: #666; font-size: 0.85em; text-align: center; }}
        
        .progress-bar {{ width: 100%; height: 8px; background: #eee; border-radius: 4px; margin-bottom: 20px; overflow: hidden; display: flex; }}
        .progress-bar-passed {{ background: #28a745; height: 100%; }}
        .progress-bar-failed {{ background: #dc3545; height: 100%; }}
        .progress-bar-skipped {{ background: #ffc107; height: 100%; }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Automation Test Report</h1>
            <p class="timestamp">Generated: {self._get_timestamp()}</p>
        </header>
        
        <div class="summary">
            <div class="summary-card total">
                <h3>Total Tests</h3>
                <div class="value">{total_tests}</div>
            </div>
            <div class="summary-card passed">
                <h3>Passed</h3>
                <div class="value">{passed_tests}</div>
            </div>
            <div class="summary-card failed">
                <h3>Failed</h3>
                <div class="value">{failed_tests}</div>
            </div>
            <div class="summary-card skipped">
                <h3>Skipped</h3>
                <div class="value">{skipped_tests}</div>
            </div>
        </div>
        
        <div class="progress-bar">
            {self._generate_progress_bar(passed_tests, failed_tests, skipped_tests, total_tests)}
        </div>
        
        <div class="test-results">
            <h2>Test Details</h2>
            <table>
                <thead>
                    <tr>
                        <th>Test Class</th>
                        <th>Test Name</th>
                        <th>Status</th>
                        <th>Time (s)</th>
                        <th>Message</th>
                    </tr>
                </thead>
                <tbody>
                    {self._generate_test_rows(test_details)}
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <p>Automation Exercise Test Report | Generated on {self._get_timestamp()}</p>
        </div>
    </div>
</body>
</html>"""
        
        return html
    
    def _get_timestamp(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _generate_progress_bar(self, passed, failed, skipped, total):
        """Generate progress bar HTML"""
        if total == 0:
            return ""
        
        passed_pct = (passed / total) * 100
        failed_pct = (failed / total) * 100
        skipped_pct = (skipped / total) * 100
        
        html = ""
        if passed_pct > 0:
            html += f'<div class="progress-bar-passed" style="width: {passed_pct}%;"></div>'
        if failed_pct > 0:
            html += f'<div class="progress-bar-failed" style="width: {failed_pct}%;"></div>'
        if skipped_pct > 0:
            html += f'<div class="progress-bar-skipped" style="width: {skipped_pct}%;"></div>'
        
        return html
    
    def _generate_test_rows(self, test_details):
        """Generate table rows for test results"""
        html = ""
        for test in test_details:
            status_class = f"status-{test['status'].lower()}"
            html += f"""
                    <tr>
                        <td>{test['classname']}</td>
                        <td>{test['name']}</td>
                        <td><span class="status-badge {status_class}">{test['status']}</span></td>
                        <td class="test-time">{test['time']}</td>
                        <td>{test['message'][:100]}</td>
                    </tr>"""
        
        return html
    
    def generate_allure_report(self):
        """Generate Allure HTML report"""
        print(f"\n{'='*70}")
        print(f"Generating Allure Report")
        print(f"{'='*70}")
        
        allure_report_dir = self.reports_dir / "allure-report"
        
        cmd = [
            "allure",
            "generate",
            str(self.allure_results_dir),
            "-o", str(allure_report_dir),
            "--clean"
        ]
        
        print(f"Command: {' '.join(cmd)}\n")
        
        try:
            result = subprocess.run(cmd, cwd=str(self.project_root))
            if result.returncode == 0:
                print(f"\n[OK] Allure report generated at: {allure_report_dir}")
                return 0
            else:
                print(f"\n[ERROR] Failed to generate Allure report")
                return 1
        except FileNotFoundError:
            print("[WARNING] Allure CLI not found. Please install it with: npm install -g allure-commandline")
            return 1
        except Exception as e:
            print(f"Error generating Allure report: {e}")
            return 1

    def clean_reports(self):
        """Clean previous test reports"""
        print(f"\nCleaning previous reports...")
        
        try:
            if self.allure_results_dir.exists():
                import shutil
                shutil.rmtree(self.allure_results_dir, ignore_errors=True)
                # Wait a moment for filesystem to catch up
                import time
                time.sleep(0.5)
            
            os.makedirs(self.allure_results_dir, exist_ok=True)
            print("[OK] Reports cleaned")
        except Exception as e:
            print(f"[WARNING] Error cleaning reports: {e}")
            # Try to create the directory anyway
            os.makedirs(self.allure_results_dir, exist_ok=True)

    def run_all_tests(self, tags=None, dry_run=False, headless=False, generate_report=False, html_report=True):
        """
        Run all tests with optional report generation
        
        Args:
            tags: Specific tags to run
            dry_run: Run in dry mode
            headless: Run in headless mode
            generate_report: Generate Allure report after tests
            html_report: Generate HTML report (enabled by default)
        """
        self.clean_reports()
        
        # Run tests
        test_result = self.run_behave(
            tags=tags,
            dry_run=dry_run,
            headless=headless
        )
        
        # Generate HTML report by default
        if html_report and not dry_run:
            html_result = self.generate_html_report()
            if html_result != 0:
                print("[WARNING] Failed to generate HTML report, continuing...")
        
        # Generate Allure report if requested
        if generate_report and test_result == 0:
            report_result = self.generate_allure_report()
            return report_result
        
        return test_result


def main():
    parser = argparse.ArgumentParser(
        description="Run Behave automation tests with Allure reporting"
    )
    
    parser.add_argument(
        "--tags", "-t",
        type=str,
        help="Run specific tags (e.g., '@RegisterUser', '@smokeTest')"
    )
    
    parser.add_argument(
        "--feature", "-f",
        type=str,
        help="Run specific feature file (e.g., 'RegisterUser.feature')"
    )
    
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run in dry mode without executing scenarios"
    )
    
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode"
    )
    
    parser.add_argument(
        "--allure",
        action="store_true",
        help="Generate Allure report after tests"
    )
    
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Clean previous reports before running tests"
    )
    
    parser.add_argument(
        "--html",
        action="store_true",
        dest="html",
        default=True,
        help="Generate HTML report (enabled by default)"
    )
    
    parser.add_argument(
        "--no-html",
        action="store_false",
        dest="html",
        help="Disable HTML report generation"
    )
    
    parser.add_argument(
        "--all-reports",
        action="store_true",
        help="Generate all report types (HTML + Allure)"
    )
    
    args = parser.parse_args()
    
    runner = TestRunner()
    
    # Clean reports if requested
    if args.clean:
        runner.clean_reports()
    
    # Run tests
    generate_allure = args.allure or args.all_reports
    generate_html = args.html
    
    exit_code = runner.run_all_tests(
        tags=args.tags,
        dry_run=args.dry_run,
        headless=args.headless,
        generate_report=generate_allure,
        html_report=generate_html
    )
    
    sys.exit(exit_code)


if __name__ == "__main__":
    main()

