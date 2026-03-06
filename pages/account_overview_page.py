from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountOverviewPage(BasePage):

    accounts_link = (By.LINK_TEXT, "Accounts Overview")
    first_account_balance = (By.XPATH, "(//table[@id='accountTable']//td[2])[1]")
    first_account_number = (By.XPATH, "(//table[@id='accountTable']//td[1]/a)[1]")

    transaction_table = (By.ID, "transactionTable")

    def go_to_accounts_overview(self):
        self.click(self.accounts_link)

    def get_first_account_balance(self):
        balance_text = self.wait.wait_for_element(self.first_account_balance).text
        return float(balance_text.replace("$", "").replace(",", ""))

    def open_first_account(self):
        self.click(self.first_account_number)

    def is_transaction_present(self, amount):
        table_text = self.wait.wait_for_element(self.transaction_table).text
        return str(amount) in table_text



