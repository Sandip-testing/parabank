from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegisterPage(BasePage):

    register_link = (By.LINK_TEXT, "Register")
    first_name = (By.ID, "customer.firstName")
    last_name = (By.ID, "customer.lastName")
    address = (By.ID, "customer.address.street")
    city = (By.ID, "customer.address.city")
    state = (By.ID, "customer.address.state")
    zip_code = (By.ID, "customer.address.zipCode")
    phone = (By.ID, "customer.phoneNumber")
    ssn = (By.ID, "customer.ssn")
    username = (By.ID, "customer.username")
    password = (By.ID, "customer.password")
    confirm = (By.ID, "repeatedPassword")
    submit = (By.XPATH, "//input[@value='Register']")

    def register_user(self, data):
        self.click(self.register_link)
        self.type(self.first_name, data["first_name"])
        self.type(self.last_name, data["last_name"])
        self.type(self.address, data["address"])
        self.type(self.city, data["city"])
        self.type(self.state, data["state"])
        self.type(self.zip_code, data["zip"])
        self.type(self.phone, data["phone"])
        self.type(self.ssn, data["ssn"])
        self.type(self.username, data["username"])
        self.type(self.password, data["password"])
        self.type(self.confirm, data["password"])
        self.click(self.submit)