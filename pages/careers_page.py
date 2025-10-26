from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CareersPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    blocks_locators = {
        "locations": (By.XPATH, "//h3[contains(text(), 'Our Locations')]"),
        "teams": (By.XPATH, "//h3[contains(text(), 'Find your calling')]"),
        "life_at_insider": (By.XPATH, "//h2[contains(text(), 'Life at Insider')]")
    }

    def verify_career_blocks(self):
        for locator in self.blocks_locators.values():
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            assert element.is_displayed()