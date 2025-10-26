from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class QACareersPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    qa_jobs_locator = (By.XPATH, "//a[text()='See all QA jobs']")
    qa_filter = (By.XPATH, "//span[@title='Quality Assurance']")
    location_filter_locator = (By.XPATH, "//span[@id='select2-filter-by-location-container']")
    istanbul_option_locator = (By.XPATH, "//li[text()='Istanbul, Turkiye']")
    department_filter_locator = (By.XPATH, "//span[@id='select2-filter-by-department-container']")
    qa_department_locator = (By.XPATH, "//li[text()='Quality Assurance']")
    qa_text_locator = (By.XPATH, "//p[contains(text(), 'Quality Assurance')]")
    jobs_locator = (By.XPATH, "//div[@class='position-list-item-wrapper bg-light']")
    view_button_locator = (By.XPATH, "//a[text()='View Role']")

    position_locator = (By.XPATH, ".//p[@class='position-title font-weight-bold']")
    department_locator = (By.XPATH, ".//span[@class='position-department text-large font-weight-600 text-primary']")
    location_locator = (By.XPATH, ".//div[@class='position-location text-large']")

    def apply_filters(self):
        self.wait.until(EC.element_to_be_clickable(self.qa_jobs_locator)).click()
        self.driver.execute_script("window.scrollBy(0, 300);")

        # The dropdown has a loading issue
        WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(self.qa_filter))

        self.wait.until(EC.element_to_be_clickable(self.location_filter_locator)).click()
        self.wait.until(EC.element_to_be_clickable(self.istanbul_option_locator)).click()

        self.wait.until(EC.element_to_be_clickable(self.department_filter_locator)).click()
        self.wait.until(EC.element_to_be_clickable(self.qa_department_locator)).click()

        assert self.wait.until(EC.visibility_of_element_located(self.qa_text_locator)).is_displayed()

    def verify_all_jobs(self):
        jobs = self.driver.find_elements(*self.jobs_locator)

        for job in jobs:
            position = job.find_element(*self.position_locator).text
            department = job.find_element(*self.department_locator).text
            location = job.find_element(*self.location_locator).text

            assert "Quality Assurance" in position
            assert "Quality Assurance" in department
            assert "Istanbul" in location

    def click_view_role(self):
        view_button = self.wait.until(EC.presence_of_element_located(self.view_button_locator))
        self.driver.execute_script("window.scrollBy(0, 300);")
        self.driver.execute_script("arguments[0].removeAttribute('target'); arguments[0].click();", view_button)