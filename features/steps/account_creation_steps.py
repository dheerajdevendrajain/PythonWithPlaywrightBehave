from behave import given, when, then
from pages.account_creation_page import AccountCreationPage


@then("Verify that 'ENTER ACCOUNT INFORMATION' is visible")
def verify_enter_account_information_is_visible(context):
    """Verify that 'ENTER ACCOUNT INFORMATION' is visible"""
    account_creation_page = AccountCreationPage(context.page)
    actual_title = account_creation_page.get_title()
    # The page returns title case, so compare appropriately
    assert "Enter Account Information" in actual_title or "ENTER ACCOUNT INFORMATION" in actual_title, \
        f"Expected 'ENTER ACCOUNT INFORMATION' but got '{actual_title}'"


@then("Verify that {string} is visible")
def verify_account_information_is_visible(context, account_information):
    account_creation_page = AccountCreationPage(context.page)
    actual_title = account_creation_page.get_title()
    assert actual_title == account_information, \
        f"Expected '{account_information}' but got '{actual_title}'"


@then("Fill account details")
def fill_account_details(context):
    account_creation_page = AccountCreationPage(context.page)
    
    # Process the data table from behave
    for row in context.table:
        account_details = {row.headings[i]: row[i] for i in range(len(row.headings))}
        
        account_creation_page.select_gender(account_details.get("Title"))
        account_creation_page.enter_name(account_details.get("Name"))
        account_creation_page.enter_password(account_details.get("Password"))
        account_creation_page.select_dob(account_details.get("Date of birth"))


@then("Select checkbox 'Sign up for our newsletter!'")
def select_newsletter_checkbox(context):
    """Select checkbox for newsletter"""
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_newsletter_checkbox("Sign up for our newsletter!")


@then("Select checkbox 'Receive special offers from our partners!'")
def select_special_offers_checkbox(context):
    """Select checkbox for special offers"""
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_newsletter_checkbox("Receive special offers from our partners!")


@then("Select checkbox {string}")
def select_checkbox(context, checkbox):
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_newsletter_checkbox(checkbox)


@then("Fill address details")
def fill_address_details(context):
    account_creation_page = AccountCreationPage(context.page)
    
    # Process the data table from behave
    for row in context.table:
        address_details = {row.headings[i]: row[i] for i in range(len(row.headings))}
        
        account_creation_page.enter_firstname(address_details.get("First name"))
        account_creation_page.enter_lastname(address_details.get("Last name"))
        account_creation_page.enter_company(address_details.get("Company"))
        account_creation_page.enter_address1(address_details.get("Address"))
        account_creation_page.enter_address2(address_details.get("Address2"))
        account_creation_page.select_country(address_details.get("Country"))
        account_creation_page.enter_state(address_details.get("State"))
        account_creation_page.enter_city(address_details.get("City"))
        account_creation_page.enter_zipcode(address_details.get("Zipcode"))
        account_creation_page.enter_mobile_number(address_details.get("Mobile Number"))


@then("Click 'Create Account' button on account creation page")
def click_create_account_button_hardcoded(context):
    """Click Create Account button on account creation page"""
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_create_account_button()


@then("Click {string} button on account creation page")
def click_create_account_button(context, button_name):
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_create_account_button()


@then("And Select checkbox 'Sign up for our newsletter!'")
def and_select_newsletter_checkbox(context):
    """Alternative step for selecting newsletter checkbox"""
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_newsletter_checkbox("Sign up for our newsletter!")


@then("And Select checkbox 'Receive special offers from our partners!'")
def and_select_special_offers_checkbox(context):
    """Alternative step for selecting special offers checkbox"""
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_newsletter_checkbox("Receive special offers from our partners!")


@then("And Select checkbox {string}")
def and_select_checkbox(context, checkbox):
    """Alternative step for selecting additional checkboxes"""
    account_creation_page = AccountCreationPage(context.page)
    account_creation_page.click_on_newsletter_checkbox(checkbox)

