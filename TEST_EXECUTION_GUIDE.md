# Test Execution Guide - Automation Exercise Project

## 📋 Table of Contents
1. [Prerequisites & Installation](#prerequisites--installation)
2. [Project Structure](#project-structure)
3. [Changes Required](#changes-required)
4. [Running Tests](#running-tests)
   - [Command Prompt Execution](#command-prompt-execution)
   - [Using Python Runner](#using-python-runner)
5. [Allure Reporting](#allure-reporting)
6. [Troubleshooting](#troubleshooting)

---

## 🔧 Prerequisites & Installation

### 1. Install Required Dependencies

```powershell
# Navigate to project directory
cd D:\workspace\PythonProject

# Install Python packages
pip install -r requirements.txt

# For Allure reporting, install Allure CLI (Windows)
npm install -g allure-commandline

# Or using scoop (if installed)
scoop install allure
```

### 2. Update requirements.txt with essential packages

The project requires:
```
playwright>=1.40.0
behave>=1.2.6
allure-behave>=2.13.2
pytest>=7.0.0
```

Run:
```powershell
pip install --upgrade -r requirements.txt
```

### 3. Install Playwright Browsers

```powershell
playwright install chromium
```

---

## 📁 Project Structure

```
PythonProject/
├── behave.ini                    # Behave configuration
├── environment.py                # Test setup/teardown hooks
├── run_tests.py                  # Test runner script
├── requirements.txt              # Python dependencies
├── features/
│   ├── RegisterUser.feature      # Feature file with scenarios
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
└── reports/
    ├── screenshots/             # Failed test screenshots
    ├── behave-report.xml        # JUnit XML report
    ├── allure-results/          # Allure raw results
    └── allure-report/           # Allure HTML report
```

---

## ⚙️ Changes Required

### 1. **environment.py Updates**
✅ Added Allure reporting support
✅ Added base URL context variable
✅ Enhanced screenshot naming with timestamps
✅ Directory creation for reports

### 2. **Step Definitions Updates**
✅ Converted Java Selenium to Python Playwright
✅ Added proper assertions with messages
✅ Added data table handling for behave
✅ Added alternative steps with "And" prefix

### 3. **Page Objects Updates**
✅ Replaced @FindBy annotations with `page.locator()`
✅ Replaced WebDriver methods with Playwright methods
✅ Used proper method names (fill, select_option, is_checked, etc.)

### 4. **behave.ini Configuration**
Current settings:
```ini
[behave]
format = pretty
show_timings = true
show_skipped = false
junit = true
outfile = reports/behave-report.xml
default_tags = ~@TestFeature
```

---

## 🚀 Running Tests

### Option 1: Command Prompt (Behave Direct)

#### Run All Tests
```powershell
cd D:\workspace\PythonProject
behave features
```

#### Run Specific Tag
```powershell
# Run only RegisterUser tests
behave features -t @RegisterUser

# Run only smoke tests
behave features -t @smokeTest

# Run multiple tags
behave features -t @RegisterUser -t @smokeTest
```

#### Run Specific Feature File
```powershell
behave features\RegisterUser.feature
```

#### Run with Allure Formatting
```powershell
behave features -f allure_behave.formatter:AllureFormatter -o reports/allure-results
```

#### Dry Run (No Execution)
```powershell
behave features --dry-run
```

#### Run with Specific Format
```powershell
# Pretty format (default)
behave features -f pretty

# JSON format
behave features -f json -o reports/behave-report.json

# Tags output
behave features -f tags
```

---

### Option 2: Using Python Runner (Recommended)

The `run_tests.py` script provides an easy way to run tests with all options.

#### Basic Usage
```powershell
cd D:\workspace\PythonProject

# Run all tests
python run_tests.py

# Run specific tag
python run_tests.py --tags @RegisterUser
python run_tests.py --tags @smokeTest

# Run specific feature
python run_tests.py --feature RegisterUser.feature

# Run with headless mode
python run_tests.py --headless

# Dry run
python run_tests.py --dry-run

# Run and generate Allure report
python run_tests.py --allure

# Complete execution with all options
python run_tests.py --tags @RegisterUser --allure --clean
```

#### Full Command Examples
```powershell
# Run RegisterUser tests with Allure reporting
python run_tests.py --tags @RegisterUser --allure

# Run all smoke tests in headless mode
python run_tests.py --tags @smokeTest --headless

# Clean reports and run fresh
python run_tests.py --clean --allure

# Dry run to validate feature files
python run_tests.py --dry-run
```

---

## 📊 Allure Reporting

### 1. Generate Allure Report

After running tests with `--allure` flag, report is auto-generated:

```powershell
# Auto-generates with runner
python run_tests.py --allure
```

Or manually:
```powershell
allure generate reports/allure-results -o reports/allure-report --clean
```

### 2. View Allure Report

```powershell
# Open in browser
allure open reports/allure-report

# Or serve on local server
allure serve reports/allure-results
```

### 3. Clean Allure Results

```powershell
# Remove all results
Remove-Item -Recurse -Force reports/allure-results/*
Remove-Item -Recurse -Force reports/allure-report/*
```

---

## 📝 RegisterUser.feature Scenarios

### Scenario 1: Register User (Positive)
**Tags:** @RegisterUser, @smokeTest

Steps:
1. Verify home page is visible
2. Click Signup/Login button
3. Enter name and email
4. Click Signup
5. Fill account details
6. Select checkboxes
7. Fill address details
8. Create account
9. Verify account created message
10. Logout and verify deletion

**Test Data:**
```
Title: Mr
Name: Test
Email: test@dj.com
Password: Test@1234
Date of birth: 11-11-2000
Address: asj, yad 12
Country: United States
Mobile Number: 9327482343
```

---

### Scenario 2: Login User (Positive)
**Tags:** @LoginUser, @smokeTest

Steps:
1. Go to home page
2. Click Signup/Login
3. Enter credentials
4. Login
5. Verify logged-in user
6. Delete account
7. Verify deletion

**Test Data:**
```
Email: abc@ghj.mm
Password: Test@1234
```

---

### Scenario 3: Logout User (Positive)
**Tags:** @LogoutUser, @smokeTest

Steps:
1. Go to home page
2. Click Signup/Login
3. Login with credentials
4. Click Logout
5. Verify back to login page

---

## 🔍 Detailed Execution Examples

### Example 1: Run RegisterUser Tests with Screenshots
```powershell
cd D:\workspace\PythonProject

# Run with default settings (non-headless, takes screenshots on failure)
python run_tests.py --tags @RegisterUser --allure

# View screenshots
explorer reports/screenshots
```

### Example 2: Run All Smoke Tests
```powershell
# Run all tests marked with @smokeTest
python run_tests.py --tags @smokeTest --allure

# View Allure report
allure open reports/allure-report
```

### Example 3: CI/CD Pipeline Execution
```powershell
# Run in headless mode with Allure reporting
python run_tests.py --headless --allure --clean

# Check exit code
echo $LASTEXITCODE
```

### Example 4: Validate Feature Files
```powershell
# Dry run to check syntax without execution
python run_tests.py --dry-run

# Specific feature file dry run
python run_tests.py --feature RegisterUser.feature --dry-run
```

---

## 📊 Report Outputs

After test execution, you'll have:

1. **JUnit XML Report** (behave.ini configured)
   - Location: `reports/behave-report.xml`
   - Use for CI/CD integration (Jenkins, Azure DevOps, etc.)

2. **Screenshots** (on test failure)
   - Location: `reports/screenshots/`
   - Naming: `test_name_YYYYMMDD_HHMMSS.png`

3. **Allure Report**
   - Raw results: `reports/allure-results/`
   - HTML report: `reports/allure-report/`
   - View with: `allure open reports/allure-report`

---

## ⚠️ Troubleshooting

### Issue 1: ModuleNotFoundError
```
Error: No module named 'playwright'
```
**Solution:**
```powershell
pip install playwright
playwright install chromium
```

### Issue 2: Allure Command Not Found
```
Error: 'allure' is not recognized
```
**Solution:**
```powershell
# Windows
npm install -g allure-commandline

# Or using scoop
scoop install allure

# Verify installation
allure --version
```

### Issue 3: Browser Not Found
```
Error: Browser is not installed
```
**Solution:**
```powershell
playwright install chromium
```

### Issue 4: Test Fails with Timeout
**Solution:**
- Increase timeout in page objects
- Add explicit waits
- Check internet connection for loading pages

### Issue 5: Headless Mode Issues
**Solution:**
- Run with `--headless` flag to see if headless mode works
- Remove `--headless` for visual debugging
- Check browser compatibility

---

## 📚 Additional Resources

### Behave Documentation
- https://behave.readthedocs.io/

### Playwright Python Documentation
- https://playwright.dev/python/

### Allure Reporting
- https://docs.qameta.io/allure/

### BDD Best Practices
- Write scenarios in plain English
- Use meaningful step definitions
- Maintain page objects for maintainability

---

## ✅ Quick Checklist

Before running tests:
- [ ] Python installed (3.8+)
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Playwright browsers installed: `playwright install chromium`
- [ ] Allure CLI installed: `npm install -g allure-commandline`
- [ ] Base URL set in environment.py
- [ ] Feature files in `features/` directory
- [ ] Page objects in `pages/` directory
- [ ] Step definitions in `features/steps/` directory

---

## 💡 Tips for Best Results

1. **Use headless mode for CI/CD**: `python run_tests.py --headless --allure`
2. **Take screenshots on failure**: Already enabled in environment.py
3. **Use meaningful test data**: Update examples in feature files
4. **Clean reports regularly**: `python run_tests.py --clean`
5. **Review Allure reports**: `allure open reports/allure-report`
6. **Check logs**: Look in console output and reports

---

**Last Updated:** April 5, 2026
**Project:** Automation Exercise - Python + Playwright + Behave + Allure

