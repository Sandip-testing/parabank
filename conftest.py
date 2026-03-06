# import pytest
# import allure
# from utilities.driver_factory import get_driver
# from config.config_reader import load_config
# from utilities.screenshot_util import take_screenshot
#
# @pytest.fixture(scope="function")
# def driver():
#     driver = get_driver()
#     config = load_config()
#     driver.get(config["base_url"])
#     yield driver
#     driver.quit()
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item):
#     outcome = yield
#     rep = outcome.get_result()
#
#     if rep.when == "call" and rep.failed:
#         driver = item.funcargs["driver"]
#         take_screenshot(driver, item.name)
#         allure.attach(
#             driver.get_screenshot_as_png(),
#             name="Failure Screenshot",
#             attachment_type=allure.attachment_type.PNG
#         )



# import pytest
# import os
# import allure
# from datetime import datetime
#
#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#
#     outcome = yield
#     rep = outcome.get_result()
#
#     if rep.when == "call" and rep.failed:
#
#         driver = item.funcargs["driver"]
#
#         screenshot_dir = "screenshots"
#         os.makedirs(screenshot_dir, exist_ok=True)
#
#         file_name = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
#         file_path = os.path.join(screenshot_dir, file_name)
#
#         driver.save_screenshot(file_path)
#
#         with open(file_path, "rb") as f:
#             allure.attach(
#                 f.read(),
#                 name="Failure Screenshot",
#                 attachment_type=allure.attachment_type.PNG
#             )



import pytest
from selenium import webdriver


@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    yield driver

    driver.quit()