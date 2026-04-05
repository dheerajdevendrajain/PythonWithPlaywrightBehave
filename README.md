# 🚀 Automation Exercise - Python Playwright + Behave + Allure

Complete automation testing project with BDD using Python, Playwright, Behave, and Allure Reporting.

## 📋 Quick Start

### 1. Initial Setup
```powershell
# Run setup verification
python setup_project.py --auto-install

# Or manually install
pip install -r requirements.txt
playwright install chromium
npm install -g allure-commandline  # Optional but recommended
```

### 2. Run Tests
```powershell
# Simple way - using Python runner
python run_tests.py

# With Allure report
python run_tests.py --allure

# View report
allure open reports/allure-report
```

### 3. Run Using Batch File (Windows)
```powershell
# Double-click or run:
run_tests.bat
```

---

## 🎯 What's Included

✅ **Page Object Model** - Well-organized page objects using Playwright  
✅ **BDD Scenarios** - Feature files with multiple test scenarios  
✅ **Step Definitions** - Behave step implementations in Python  
✅ **Allure Reporting** - Beautiful test reports with screenshots  
✅ **Error Handling** - Screenshots on test failures  
✅ **Test Runner** - Python script to run tests with various options  
✅ **Documentation** - Complete guides and command references  

---

## 🏃 Running Tests - Quick Commands

### Using Python Runner (Recommended)
```powershell
# Run all tests
python run_tests.py

# Run specific tag
python run_tests.py --tags @RegisterUser

# Run with Allure report
python run_tests.py --allure

# Run in headless mode
python run_tests.py --headless

# Complete: Clean + Run + Report
python run_tests.py --clean --allure
```

### Using Behave Directly
```powershell
# Run all features
behave features

# Run specific tag
behave features -t @RegisterUser

# Run with Allure formatter
behave features -f allure_behave.formatter:AllureFormatter -o reports/allure-results

# Dry run (validate only)
behave features --dry-run
```

### View Reports
```powershell
# Open Allure report
allure open reports/allure-report

# Serve Allure results
allure serve reports/allure-results
```

---

## 📁 Project Structure

```
PythonProject/
├── features/
│   ├── RegisterUser.feature
│   └── steps/
│       ├── account_creation_steps.py
│       ├── account_home_page_steps.py
│       ├── home_page_steps.py
│       └── login_page_steps.py
├── pages/
│   ├── base_page.py
│   ├── account_creation_page.py
│   ├── account_home_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── signup_page.py
├── reports/
│   ├── screenshots/
│   ├── allure-results/
│   ├── allure-report/
│   └── behave-report.xml
├── environment.py
├── behave.ini
├── requirements.txt
├── run_tests.py
├── run_tests.bat
└── setup_project.py
```

---

## 🧪 Test Scenarios

Three main scenarios in RegisterUser.feature:
1. **Register User** (@RegisterUser) - Complete signup workflow
2. **Login User** (@LoginUser) - Login and verification
3. **Logout User** (@LogoutUser) - Logout functionality

All tagged with @smokeTest for easy filtering.

---

## 🔧 Setup & Verification

```powershell
# Check dependencies
python setup_project.py

# Auto-install
python setup_project.py --auto-install
```

---

## 💡 Key Commands

```powershell
# Run everything: Clean + Test + Report
python run_tests.py --clean --allure

# Run RegisterUser tests
python run_tests.py --tags @RegisterUser --allure

# CI/CD execution (headless)
python run_tests.py --headless --allure

# Interactive menu
run_tests.bat
```

---

**Status**: ✅ Ready for Use  
**Last Updated**: April 5, 2026

