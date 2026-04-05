from pages.base_page import BasePage


class AccountCreationPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.title = self.page.locator("//*[@id=\"form\"]/div/div/div/div[1]/h2/b")
        self.gender_mr = self.page.locator("#id_gender1")
        self.gender_mrs = self.page.locator("#id_gender2")
        self.name = self.page.locator("#name")
        self.email = self.page.locator("#email")
        self.password = self.page.locator("#password")
        self.dob_day = self.page.locator("#days")
        self.dob_month = self.page.locator("#months")
        self.dob_years = self.page.locator("#years")
        self.first_name = self.page.locator("#first_name")
        self.last_name = self.page.locator("#last_name")
        self.company_name = self.page.locator("#company")
        self.address1 = self.page.locator("#address1")
        self.address2 = self.page.locator("#address2")
        self.country_dropdown = self.page.locator("#country")
        self.state = self.page.locator("#state")
        self.city = self.page.locator("#city")
        self.zipcode = self.page.locator("#zipcode")
        self.mobile_number = self.page.locator("#mobile_number")
        self.create_button = self.page.locator("//*[@data-qa='create-account']")
        self.newsletter_checkbox = self.page.locator("#newsletter")
        self.optin_checkbox = self.page.locator("#optin")
        self.create_account_button = self.page.locator("//*[@data-qa = 'create-account']")

    def get_title(self):
        return self.title.text_content()

    def select_gender(self, gender):
        if gender.lower() == "mr":
            self.gender_mr.click()
        elif gender.lower() == "mrs":
            self.gender_mrs.click()

    def enter_name(self, name):
        self.name.fill(name)

    def enter_email(self, email):
        self.email.fill(email)

    def enter_password(self, password):
        self.password.fill(password)

    def select_dob(self, date_of_birth):
        dob = date_of_birth.split("-")
        self.dob_day.select_option(value=dob[0])
        self.dob_month.select_option(value=dob[1])
        self.dob_years.select_option(value=dob[2])

    def click_on_newsletter_checkbox(self, checkbox):
        self.newsletter_checkbox.scroll_into_view_if_needed()
        if checkbox.lower() == "sign up for our newsletter!":
            if not self.newsletter_checkbox.is_checked():
                self.newsletter_checkbox.click()
        elif checkbox.lower() == "receive special offers from our partners!":
            if not self.optin_checkbox.is_checked():
                self.optin_checkbox.click()

    def enter_firstname(self, first_name):
        self.first_name.fill(first_name)

    def enter_lastname(self, last_name):
        self.last_name.fill(last_name)

    def enter_company(self, company):
        self.company_name.fill(company)

    def enter_address1(self, address_line1):
        self.address1.fill(address_line1)

    def enter_address2(self, address_line2):
        self.address2.fill(address_line2)

    def select_country(self, country):
        self.country_dropdown.scroll_into_view_if_needed()
        self.country_dropdown.select_option(label=country)

    def enter_state(self, state):
        self.state.fill(state)

    def enter_city(self, city_name):
        self.city.fill(city_name)

    def enter_zipcode(self, zipcode):
        self.zipcode.fill(zipcode)

    def enter_mobile_number(self, mobile_number):
        self.mobile_number.fill(mobile_number)

    def click_on_create_account_button(self):
        self.create_account_button.click()
