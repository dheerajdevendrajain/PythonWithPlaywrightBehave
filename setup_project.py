#!/usr/bin/env python
"""
Setup and Verification Script for Automation Exercise Project
Run this before executing tests to ensure all dependencies are properly installed
"""

import subprocess
import sys
import os
from pathlib import Path


class ProjectSetup:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.requirements_file = self.project_root / "requirements.txt"
        self.errors = []
        self.warnings = []

    def print_header(self, title):
        """Print formatted header"""
        print(f"\n{'='*70}")
        print(f"  {title}")
        print(f"{'='*70}")

    def check_python_version(self):
        """Check Python version (3.8+ required)"""
        self.print_header("1. Checking Python Version")
        
        version = sys.version_info
        print(f"   Python Version: {version.major}.{version.minor}.{version.micro}")
        
        if version.major == 3 and version.minor >= 8:
            print("   ✅ Python version is compatible")
            return True
        else:
            error = f"❌ Python 3.8+ required (Current: {version.major}.{version.minor})"
            print(error)
            self.errors.append(error)
            return False

    def check_pip(self):
        """Check if pip is installed"""
        self.print_header("2. Checking pip Installation")
        
        try:
            result = subprocess.run(
                ["pip", "--version"],
                capture_output=True,
                text=True
            )
            print(f"   {result.stdout.strip()}")
            print("   ✅ pip is installed")
            return True
        except FileNotFoundError:
            error = "❌ pip not found. Please install pip."
            print(error)
            self.errors.append(error)
            return False

    def check_required_packages(self):
        """Check if all required Python packages are installed"""
        self.print_header("3. Checking Required Python Packages")
        
        required_packages = [
            "playwright",
            "behave",
            "allure-behave",
            "pytest"
        ]
        
        missing_packages = []
        installed_packages = []
        
        for package in required_packages:
            try:
                __import__(package.replace("-", "_"))
                installed_packages.append(package)
                print(f"   ✅ {package}")
            except ImportError:
                missing_packages.append(package)
                print(f"   ❌ {package} - NOT INSTALLED")
        
        if missing_packages:
            warning = f"⚠️  Missing packages: {', '.join(missing_packages)}"
            print(f"\n   {warning}")
            self.warnings.append(warning)
            return False
        
        print("\n   ✅ All required packages are installed")
        return True

    def check_playwright_browsers(self):
        """Check if Playwright browsers are installed"""
        self.print_header("4. Checking Playwright Browsers")
        
        try:
            from playwright.sync_api import sync_playwright
            
            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch(headless=True)
                    browser.close()
                    print("   ✅ Chromium browser is installed and working")
                    return True
                except Exception as e:
                    warning = f"⚠️  Chromium browser issue: {str(e)[:50]}..."
                    print(f"   {warning}")
                    self.warnings.append(warning)
                    return False
        except Exception as e:
            error = f"❌ Error checking browsers: {str(e)}"
            print(error)
            self.errors.append(error)
            return False

    def check_allure_cli(self):
        """Check if Allure CLI is installed"""
        self.print_header("5. Checking Allure CLI")
        
        try:
            result = subprocess.run(
                ["allure", "--version"],
                capture_output=True,
                text=True
            )
            print(f"   {result.stdout.strip()}")
            print("   ✅ Allure CLI is installed")
            return True
        except FileNotFoundError:
            warning = "⚠️  Allure CLI not installed. Reports can still be generated locally."
            print(f"   {warning}")
            print("   💡 To install: npm install -g allure-commandline")
            self.warnings.append(warning)
            return False

    def check_project_structure(self):
        """Check if required project directories and files exist"""
        self.print_header("6. Checking Project Structure")
        
        required_paths = {
            "Features Directory": self.project_root / "features",
            "Steps Directory": self.project_root / "features" / "steps",
            "Pages Directory": self.project_root / "pages",
            "Reports Directory": self.project_root / "reports",
            "behave.ini": self.project_root / "behave.ini",
            "environment.py": self.project_root / "environment.py",
            "RegisterUser.feature": self.project_root / "features" / "RegisterUser.feature",
        }
        
        all_exist = True
        for name, path in required_paths.items():
            if path.exists():
                print(f"   ✅ {name}: {path.name}")
            else:
                error = f"❌ {name} NOT FOUND: {path}"
                print(error)
                self.errors.append(error)
                all_exist = False
        
        return all_exist

    def create_report_directories(self):
        """Create necessary report directories"""
        self.print_header("7. Creating Report Directories")
        
        directories = [
            self.project_root / "reports",
            self.project_root / "reports" / "screenshots",
            self.project_root / "reports" / "allure-results",
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            print(f"   ✅ {directory.relative_to(self.project_root)}")

    def install_missing_packages(self):
        """Install missing Python packages"""
        if not self.warnings:
            return True
        
        self.print_header("8. Installing Missing Packages")
        
        try:
            print("   Running: pip install -r requirements.txt")
            result = subprocess.run(
                ["pip", "install", "-r", str(self.requirements_file)],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                print("   ✅ Packages installed successfully")
                return True
            else:
                error = f"❌ Installation failed: {result.stderr}"
                print(error)
                self.errors.append(error)
                return False
        except Exception as e:
            error = f"❌ Error installing packages: {str(e)}"
            print(error)
            self.errors.append(error)
            return False

    def install_playwright_browsers(self):
        """Install Playwright browsers"""
        self.print_header("9. Installing Playwright Browsers")
        
        try:
            print("   Running: playwright install chromium")
            result = subprocess.run(
                ["playwright", "install", "chromium"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                print("   ✅ Chromium browser installed successfully")
                return True
            else:
                warning = f"⚠️  Playwright installation: {result.stderr[:100]}..."
                print(warning)
                self.warnings.append(warning)
                return False
        except Exception as e:
            warning = f"⚠️  Could not install browsers: {str(e)}"
            print(warning)
            self.warnings.append(warning)
            return False

    def print_summary(self):
        """Print verification summary"""
        self.print_header("SETUP SUMMARY")
        
        if not self.errors and not self.warnings:
            print("\n   ✅ All checks passed! Project is ready to run tests.\n")
            print("   You can now run tests using:")
            print("   • Command: behave features")
            print("   • Or: python run_tests.py --allure")
            return True
        
        if self.warnings:
            print(f"\n   ⚠️  WARNINGS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"      • {warning}")
        
        if self.errors:
            print(f"\n   ❌ ERRORS ({len(self.errors)}):")
            for error in self.errors:
                print(f"      • {error}")
            return False
        
        return True

    def run_setup(self, auto_install=False):
        """Run complete setup and verification"""
        print("\n" + "="*70)
        print("   AUTOMATION EXERCISE - PROJECT SETUP & VERIFICATION")
        print("="*70)
        
        # Perform checks
        self.check_python_version()
        self.check_pip()
        self.check_required_packages()
        self.check_playwright_browsers()
        self.check_allure_cli()
        self.check_project_structure()
        self.create_report_directories()
        
        # Auto-install if requested
        if auto_install and (self.warnings or self.errors):
            self.install_missing_packages()
            self.install_playwright_browsers()
        
        # Print summary
        return self.print_summary()


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Setup and verify Automation Exercise project"
    )
    parser.add_argument(
        "--auto-install",
        action="store_true",
        help="Automatically install missing dependencies"
    )
    
    args = parser.parse_args()
    
    setup = ProjectSetup()
    success = setup.run_setup(auto_install=args.auto_install)
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

