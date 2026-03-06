from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class TransferFundsPage(BasePage):

    transfer_link = (By.LINK_TEXT, "Transfer Funds")
    amount = (By.ID, "amount")
    transfer_btn = (By.XPATH, "//input[@value='Transfer']")

    def transfer(self, amt):
        self.click(self.transfer_link)
        self.type(self.amount, amt)
        self.click(self.transfer_btn)


