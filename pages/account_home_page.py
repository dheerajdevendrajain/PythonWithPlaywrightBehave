from pages.base_page import BasePage


class AccountHomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.account_creation_message = self.page.locator("//h2/b")
        self.continue_button = self.page.locator("//a[@data-qa='continue-button']")
        self.logged_in_user = self.page.locator("//li[10]//a[1]")
        self.account_deletion_message = self.page.locator("//b[normalize-space()='Account Deleted!']")
        self.continue_button_on_deleted_account_page = self.page.locator("//a[@class='btn btn-primary']")
        self.delete_account_link = self.page.locator("//a[contains(text(), 'Delete Account')]")
        self.logout_link = self.page.locator("//a[contains(text(), 'Logout')]")

    def verify_account_created_message(self):
        return self.account_creation_message.text_content()

    def get_logged_in_user(self):
        return self.logged_in_user.text_content()

    def click_on_continue_button_on_account_created_page(self):
        self.continue_button.click()

    def verify_account_deletion_message(self):
        return self.account_deletion_message.text_content()

    def click_on_continue_button_on_deleted_account_page(self):
        self.continue_button_on_deleted_account_page.click()

    def click_on_delete_account_link(self):
        self.delete_account_link.click()

    def click_on_logout_link(self):
        self.logout_link.click()
