from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.signup_login_link = page.locator("xpath=//a[contains(text(),'Signup / Login')]")
        self.contact_us_link = page.locator("xpath=//a[contains(text(),'Contact us')]")
        self.category_heading = page.locator("xpath=//h2[contains(text(),'Category')]")
        self.products_link = page.locator("css=.navbar-nav li a[href='/products']")
        self.test_cases_link = page.locator("xpath=//a[contains(text(),'Test Cases')]")

    def click_signup_login(self):
        """Click on Signup/Login link"""
        self.signup_login_link.click()

    def click_contact_us(self):
        """Click on Contact Us link"""
        self.contact_us_link.click()

    def click_products_link(self):
        """Click on Products link"""
        self.products_link.click()

    def click_test_cases_link(self):
        """Click on Test Cases link"""
        self.test_cases_link.click()

    def get_category_heading_text(self):
        """Get text from Category heading"""
        return self.category_heading.text_content()

    def get_page_title(self):
        """Get the page title"""
        return self.page.title()
