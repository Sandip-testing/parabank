from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class BillPayPage(BasePage):

    bill_link = (By.LINK_TEXT, "Bill Pay")
    payee = (By.NAME, "payee.name")
    address = (By.NAME, "payee.address.street")
    city = (By.NAME, "payee.address.city")
    state = (By.NAME, "payee.address.state")
    zip_code = (By.NAME, "payee.address.zipCode")
    phone = (By.NAME, "payee.phoneNumber")
    account = (By.NAME, "payee.accountNumber")
    verify = (By.NAME, "verifyAccount")
    amount = (By.NAME, "amount")
    send_btn = (By.XPATH, "//input[@value='Send Payment']")

    def pay_bill(self, data):
        self.click(self.bill_link)
        self.type(self.payee, data["payee"])
        self.type(self.address, data["address"])
        self.type(self.city, data["city"])
        self.type(self.state, data["state"])
        self.type(self.zip_code, data["zip"])
        self.type(self.phone, data["phone"])
        self.type(self.account, data["account"])
        self.type(self.verify, data["account"])
        self.type(self.amount, data["amount"])
        self.click(self.send_btn)