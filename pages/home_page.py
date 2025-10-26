from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from pages.careers_page import CareersPage


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    cookie_accept_locator = (By.XPATH, "//a[contains(text(), 'Accept') or contains(@class, 'accept')]")
    company_menu_locator = (By.XPATH, "//nav//a[contains(@class, 'dropdown-toggle') and contains(text(), 'Company')]")
    careers_locator = (By.XPATH, "//a[text()='Careers']")

    def accept_cookies(self):
        self.wait.until(
            EC.element_to_be_clickable(self.cookie_accept_locator)
        ).click()

    def navigate_to_careers(self):
        company_menu = self.wait.until(
            EC.element_to_be_clickable(self.company_menu_locator)
        )
        ActionChains(self.driver).move_to_element(company_menu).perform()
        self.wait.until(
            EC.element_to_be_clickable(self.careers_locator)
        ).click()

        return CareersPage(self.driver)