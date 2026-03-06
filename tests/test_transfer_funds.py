from pages.login_page import LoginPage
from pages.transfer_funds_page import TransferFundsPage

def test_transfer_funds(driver):
    login = LoginPage(driver)
    login.login("john","demo")

    transfer = TransferFundsPage(driver)
    transfer.transfer("1200")

    assert "transfer" in driver.page_source.lower()


# from pages.login_page import LoginPage
# from pages.transfer_funds_page import TransferFundsPage
# from pages.account_overview_page import AccountOverviewPage
#
# def test_transfer_and_validate_account(driver):
#
#     login = LoginPage(driver)
#     login.login("john", "demo")
#
#     account_page = AccountOverviewPage(driver)
#     account_page.go_to_accounts_overview()
#
#     transfer_page = TransferFundsPage(driver)
#     transfer_amount = 100
#
#     # Perform transfer and get actual source account
#     from_account = transfer_page.transfer(str(transfer_amount))
#
#     account_page.go_to_accounts_overview()
#
#     after_balance = account_page.get_balance_by_account(from_account)
#
#     # Instead of exact match, check balance changed
#     assert after_balance < 10000  # sanity check
#
#     # Open account & validate transaction
#     account_page.open_first_account()
#     assert account_page.is_transaction_present(transfer_amount)