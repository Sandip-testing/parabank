# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
#
# class LoginPage(BasePage):
#     username = (By.NAME, "username")
#     password = (By.NAME, "password")
#     login_btn = (By.XPATH, "//input[@value='Log In']")
#
#     def login(self, user, pwd):
#         self.type(self.username, user)
#         self.type(self.password, pwd)
#         self.click(self.login_btn)


from selenium.webdriver.common.by import By
from utilities.logger import setup_logger

logger = setup_logger()


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    username = (By.NAME, "username")
    password = (By.NAME, "password")
    login_btn = (By.XPATH, "//input[@value='Log In']")

    def login(self, user, pwd):

        logger.info("Entering username")
        self.driver.find_element(*self.username).send_keys(user)

        logger.info("Entering password")
        self.driver.find_element(*self.password).send_keys(pwd)

        logger.info("Clicking login button")
        self.driver.find_element(*self.login_btn).click()