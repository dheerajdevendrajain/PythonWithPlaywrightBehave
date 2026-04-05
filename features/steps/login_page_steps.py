from behave import given, when, then
from pages.login_page import LoginPage
from pages.signup_page import SignupPage


@then("Enter name {string} and email address {string}")
def enter_name_and_email_address(context, name, email):
    signup_page = SignupPage(context.page)
    signup_page.enter_name(name)
    signup_page.enter_email(email)


@then("Enter name 'test' and email address 'test@dj.com'")
def enter_hardcoded_name_and_email(context):
    """Hardcoded step for test data"""
    signup_page = SignupPage(context.page)
    signup_page.enter_name("test")
    signup_page.enter_email("test@dj.com")


@then("Click 'Signup' button on login page")
def click_signup_button_hardcoded(context):
    """Click 'Signup' button on login page"""
    signup_page = SignupPage(context.page)
    signup_page.click_signup_button()


@then("Click {string} button on login page")
def click_signup_button(context, button_name):
    signup_page = SignupPage(context.page)
    signup_page.click_signup_button()


@then("Verify 'New User Signup!' is visible")
def verify_new_user_signup_hardcoded(context):
    """Verify 'New User Signup!' is visible"""
    login_page = LoginPage(context.page)
    actual_text = login_page.get_new_user_signup_text()
    assert "New User Signup" in actual_text, \
        f"Expected 'New User Signup' but got '{actual_text}'"


@then("Verify {string} is visible")
def verify_new_user_signup_is_visible(context, hyperlink):
    login_page = LoginPage(context.page)
    actual_text = login_page.get_new_user_signup_text()
    assert hyperlink == actual_text, \
        f"Expected '{hyperlink}' but got '{actual_text}'"


@then("Enter email address {string} and password {string} on login page")
def enter_email_address_and_password_on_login_page(context, email, password):
    login_page = LoginPage(context.page)
    login_page.enter_email(email)
    login_page.enter_password(password)


@then("Enter email address 'abc@ghj.mm' and password 'Test@1234' on login page")
def enter_hardcoded_email_and_password_on_login_page(context):
    """Hardcoded step for specific email and password"""
    login_page = LoginPage(context.page)
    login_page.enter_email("abc@ghj.mm")
    login_page.enter_password("Test@1234")



@then("Click 'login' button on login button")
def click_login_button_hardcoded(context):
    """Click 'login' button on login button"""
    login_page = LoginPage(context.page)
    login_page.click_login_button()


@then("Verify 'Login to your account' is visible on login page")
def verify_login_to_your_account_hardcoded(context):
    """Verify 'Login to your account' is visible on login page"""
    login_page = LoginPage(context.page)
    actual_text = login_page.get_login_text()
    assert "Login to your account" in actual_text, \
        f"Expected 'Login to your account' but got '{actual_text}'"

