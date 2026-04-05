from pages.base_page import BasePage


class SignupPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.signup_name = page.locator("xpath=//input[@placeholder='Name']")
        self.signup_email = page.locator("xpath=//input[@data-qa='signup-email']")
        self.name_field = page.locator("xpath=//input[@name='name']")
        self.email_field = page.locator("xpath=//input[@name='email']")
        self.signup_button = page.locator("xpath=//button[contains(text(),'Signup')]")
        self.password_field = page.locator("id=password")
        self.create_account_button = page.locator("name=submitAccount")
        self.error_message = page.locator(".alert-danger")

    def enter_email(self, email):
        self.signup_email.fill(email)

    def click_signup_button(self):
        self.signup_button.click()

    def enter_password(self, password):
        self.password_field.fill(password)

    def click_create_account_button(self):
        self.create_account_button.click()

    def get_error_message(self):
        return self.error_message.text_content()

    def enter_email_signup(self, email):
        self.signup_email.fill(email)

    def enter_name(self, name):
        self.signup_name.fill(name)
