# from pages.login_page import LoginPage
#
# def test_valid_login(driver):
#     login = LoginPage(driver)
#     login.login("john","demo")
#     assert "overview" in driver.current_url
#


from utilities.logger import setup_logger
from pages.login_page import LoginPage

logger = setup_logger()

def test_valid_login(driver):

    logger.info("Starting login test")

    login = LoginPage(driver)
    login.login("john", "demo")

    logger.info("Login successful")

    assert "overview" in driver.current_url