#!/usr/bin/env python
"""
Quick Test Execution Commands Reference
Copy and paste these commands into PowerShell to run tests
"""

COMMANDS = {
    "Quick Start": {
        "Run all tests": "python run_tests.py",
        "Run with Allure report": "python run_tests.py --allure",
        "View Allure report": "allure open reports/allure-report",
    },
    
    "Behave Direct Commands": {
        "Run all features": "behave features",
        "Run RegisterUser tests": "behave features -t @RegisterUser",
        "Run smoke tests": "behave features -t @smokeTest",
        "Run with Allure formatter": "behave features -f allure_behave.formatter:AllureFormatter -o reports/allure-results",
        "Dry run": "behave features --dry-run",
        "Run specific feature": "behave features/RegisterUser.feature",
    },
    
    "Python Runner Commands": {
        "Run all tests": "python run_tests.py",
        "Run RegisterUser tests": "python run_tests.py --tags @RegisterUser",
        "Run smoke tests": "python run_tests.py --tags @smokeTest",
        "Run with headless mode": "python run_tests.py --headless",
        "Run with Allure report": "python run_tests.py --allure",
        "Clean and run": "python run_tests.py --clean --allure",
        "Dry run": "python run_tests.py --dry-run",
        "Run specific feature": "python run_tests.py --feature RegisterUser.feature",
        "Complete execution": "python run_tests.py --tags @RegisterUser --allure --clean",
    },
    
    "Allure Reporting": {
        "Generate report": "allure generate reports/allure-results -o reports/allure-report --clean",
        "View report": "allure open reports/allure-report",
        "Serve results": "allure serve reports/allure-results",
        "Clean results": "Remove-Item -Recurse -Force reports/allure-results/*",
    },
    
    "Troubleshooting": {
        "Install dependencies": "pip install -r requirements.txt",
        "Install Playwright": "playwright install chromium",
        "Install Allure": "npm install -g allure-commandline",
        "Check Allure version": "allure --version",
        "Update all packages": "pip install --upgrade -r requirements.txt",
    }
}


def print_commands():
    """Print all available commands"""
    print("\n" + "="*80)
    print("QUICK TEST EXECUTION COMMANDS REFERENCE")
    print("="*80 + "\n")
    
    for category, commands in COMMANDS.items():
        print(f"\n📌 {category.upper()}")
        print("-" * 80)
        
        for description, command in commands.items():
            print(f"\n  {description}:")
            print(f"  $ {command}\n")
    
    print("\n" + "="*80)
    print("\n💡 EXAMPLES:\n")
    
    examples = [
        ("Run all tests with Allure", "python run_tests.py --allure"),
        ("Run RegisterUser tests", "python run_tests.py --tags @RegisterUser"),
        ("Run in headless mode", "python run_tests.py --headless --allure"),
        ("View Allure report", "allure open reports/allure-report"),
        ("Run specific feature", "python run_tests.py --feature RegisterUser.feature"),
    ]
    
    for example_desc, example_cmd in examples:
        print(f"  {example_desc}:")
        print(f"  > {example_cmd}\n")


if __name__ == "__main__":
    print_commands()

