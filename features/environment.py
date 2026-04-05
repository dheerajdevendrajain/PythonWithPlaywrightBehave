from playwright.sync_api import sync_playwright
import os
from datetime import datetime
import stat

def before_all(context):
    """Set up Playwright before all tests."""
    try:
        context.playwright = sync_playwright().start()
        print("[INFO] Playwright started successfully")
        
        context.browser = context.playwright.chromium.launch(headless=False)  # Set to False to see browser window
        print("[INFO] Browser launched successfully")
        
        # Create reports directory if it doesn't exist
        try:
            os.makedirs("reports/screenshots", exist_ok=True)
            os.makedirs("reports/allure-results", exist_ok=True)
            
            # Ensure write permissions on the directories
            os.chmod("reports", stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
            os.chmod("reports/screenshots", stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
            os.chmod("reports/allure-results", stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
        except PermissionError as e:
            print(f"[WARNING] Could not create reports directories: {e}")
            print("   Please ensure the reports directory has write permissions.")
        except Exception as e:
            print(f"[WARNING] Error setting up reports directory: {e}")
    except Exception as e:
        print(f"[ERROR] Failed to set up Playwright browser: {e}")
        print(f"[ERROR] Make sure Playwright browsers are installed. Run: playwright install")
        raise

def before_scenario(context, scenario):
    """Set up a new browser page before each scenario."""
    try:
        if not hasattr(context, 'browser') or context.browser is None:
            raise RuntimeError("Browser not initialized. Check before_all hook.")
        
        context.page = context.browser.new_page()
        print(f"[INFO] Page created for scenario: {scenario.name}")
        
        # Set base URL for navigation
        context.base_url = "https://www.automationexercise.com/"
    except Exception as e:
        print(f"[ERROR] Failed to create browser page: {e}")
        raise

def after_scenario(context, scenario):
    """Capture a screenshot on failure and close the page."""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if scenario.status == "failed":
            screenshot_name = f"{scenario.name.replace(' ', '_')}_{timestamp}.png"
            screenshot_path = f"reports/screenshots/{screenshot_name}"
            if hasattr(context, 'page') and context.page:
                context.page.screenshot(path=screenshot_path)
                print(f"\n[FAILURE] Screenshot saved: {screenshot_path}")
        
        if hasattr(context, 'page') and context.page:
            context.page.close()
    except Exception as e:
        print(f"[WARNING] Error in after_scenario: {e}")

def after_all(context):
    """Close the browser and stop Playwright after all tests."""
    try:
        if hasattr(context, 'browser') and context.browser:
            context.browser.close()
            print("[INFO] Browser closed successfully")
        
        if hasattr(context, 'playwright') and context.playwright:
            context.playwright.stop()
            print("[INFO] Playwright stopped successfully")
    except Exception as e:
        print(f"[WARNING] Error cleaning up Playwright: {e}")
