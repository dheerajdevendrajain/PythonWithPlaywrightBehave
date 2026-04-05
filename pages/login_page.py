from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.email_field = page.locator("input[name='email']")
        self.password_field = page.locator("input[name='password']")
        self.login_button = page.locator("//button[contains(text(),'Login')]")
        self.error_message = page.locator("xpath=//div[@class='alert-danger']")
        self.login_text = page.locator("xpath=//h2[normalize-space()='Login to your account']")
        self.new_user_signup = page.locator("xpath=//h2[normalize-space()='New User Signup!']")

    def enter_email(self, email):
        """Fill email field with provided email"""
        self.email_field.fill(email)

    def enter_password(self, password):
        """Fill password field with provided password"""
        self.password_field.fill(password)

    def click_login_button(self):
        """Click the login button"""
        self.login_button.click()

    def get_error_message(self):
        """Get error message text"""
        return self.error_message.text_content()

    def get_new_user_signup_text(self):
        """Get new user signup heading text"""
        return self.new_user_signup.text_content()

    def get_login_text(self):
        """Get login heading text"""
        return self.login_text.text_content()
