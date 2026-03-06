import os
from datetime import datetime

def take_screenshot(driver, name):
    folder = "reports/screenshots"
    os.makedirs(folder, exist_ok=True)
    file_name = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    driver.save_screenshot(os.path.join("screenshots"))