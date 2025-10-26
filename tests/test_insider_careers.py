import pytest
from selenium import webdriver

from pages.home_page import HomePage
from pages.qa_careers_page import QACareersPage


class TestExample:
    @pytest.fixture
    def driver(self):
        driver = webdriver.Chrome()
        driver.maximize_window()

        yield driver

        driver.quit()


    def test_insider(self, driver):

        driver.get("https://useinsider.com/")
        assert "useinsider.com" in driver.current_url
        assert "Insider" in driver.title

        home_page = HomePage(driver)
        home_page.accept_cookies()
        careers_page = home_page.navigate_to_careers()
        careers_page.verify_career_blocks()

        driver.get("https://useinsider.com/careers/quality-assurance/")

        qa_page = QACareersPage(driver)
        qa_page.apply_filters()
        qa_page.verify_all_jobs()
        qa_page.click_view_role()

        assert "jobs.lever.co" in driver.current_url
