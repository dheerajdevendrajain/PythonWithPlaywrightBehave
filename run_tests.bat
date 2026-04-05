@REM Test Execution Batch Scripts for Windows
@REM Usage: Double-click or run from command prompt

@echo off
setlocal enabledelayedexpansion

:menu
cls
echo.
echo ===============================================================================
echo                   AUTOMATION EXERCISE - TEST RUNNER
echo ===============================================================================
echo.
echo Choose an option:
echo.
echo   1. Run All Tests
echo   2. Run RegisterUser Tests (@RegisterUser)
echo   3. Run Smoke Tests (@smokeTest)
echo   4. Run with Allure Report
echo   5. Run in Headless Mode
echo   6. Dry Run (Validate Features)
echo   7. Clean Reports and Run Fresh
echo   8. View Allure Report
echo   9. Open Test Guide
echo   0. Exit
echo.
set /p choice="Enter your choice [0-9]: "

if "%choice%"=="1" goto run_all
if "%choice%"=="2" goto run_register
if "%choice%"=="3" goto run_smoke
if "%choice%"=="4" goto run_allure
if "%choice%"=="5" goto run_headless
if "%choice%"=="6" goto run_dryrun
if "%choice%"=="7" goto run_clean
if "%choice%"=="8" goto open_allure
if "%choice%"=="9" goto open_guide
if "%choice%"=="0" goto exit
echo Invalid choice. Please try again.
timeout /t 2 > nul
goto menu

:run_all
cls
echo Running All Tests...
python run_tests.py
pause
goto menu

:run_register
cls
echo Running RegisterUser Tests...
python run_tests.py --tags @RegisterUser
pause
goto menu

:run_smoke
cls
echo Running Smoke Tests...
python run_tests.py --tags @smokeTest
pause
goto menu

:run_allure
cls
echo Running Tests with Allure Report...
python run_tests.py --allure
if %errorlevel% equ 0 (
    echo.
    echo Opening Allure Report...
    timeout /t 2 > nul
    allure open reports/allure-report
)
pause
goto menu

:run_headless
cls
echo Running Tests in Headless Mode...
python run_tests.py --headless --allure
pause
goto menu

:run_dryrun
cls
echo Running Dry Run (No Execution)...
python run_tests.py --dry-run
pause
goto menu

:run_clean
cls
echo Cleaning Reports and Running Fresh Tests...
python run_tests.py --clean --allure
pause
goto menu

:open_allure
cls
if exist "reports\allure-report\index.html" (
    echo Opening Allure Report...
    allure open reports/allure-report
) else (
    echo Allure report not found. Run tests with --allure flag first.
    echo.
    echo Example: python run_tests.py --allure
    pause
)
goto menu

:open_guide
cls
if exist "TEST_EXECUTION_GUIDE.md" (
    echo Opening Test Execution Guide...
    start notepad TEST_EXECUTION_GUIDE.md
) else (
    echo Guide file not found.
)
timeout /t 1 > nul
goto menu

:exit
echo Exiting...
exit /b 0

