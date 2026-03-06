from config.config_reader import load_config
from utilities.wait_util import WaitUtil

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        config = load_config()
        self.wait = WaitUtil(driver, config["timeout"])

    def click(self, locator):
        self.wait.wait_for_element(locator).click()

    def type(self, locator, text):
        self.wait.wait_for_element(locator).click()
        self.wait.wait_for_element(locator).send_keys(text)
