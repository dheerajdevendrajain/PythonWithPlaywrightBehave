from behave import given, when, then
from pages.home_page import HomePage


@when("Navigate to url {string}")
def navigate_to_url(context, url):
    """Navigate to the provided URL"""
    context.page.goto(url)


@given("Navigate to home page")
def navigate_to_home_page(context):
    """Navigate to the base home page"""
    context.page.goto(context.base_url)


@then("Verify that home page is visible successfully")
def verify_home_page_is_visible(context):
    """Verify home page is loaded with correct title"""
    # First navigate to home page if not already there
    if context.page.url == "about:blank":
        context.page.goto(context.base_url)
    
    home_page = HomePage(context.page)
    actual_title = home_page.get_page_title()
    assert actual_title == "Automation Exercise", \
        f"Expected 'Automation Exercise' but got '{actual_title}'"


@then("Click on 'Signup / Login' button")
def click_on_signup_login_button(context):
    """Click on the signup/login button on home page"""
    home_page = HomePage(context.page)
    home_page.click_signup_login()
