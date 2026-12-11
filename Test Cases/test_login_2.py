from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
from conftest import setup_login
from pages import login_page
from config import (BASE_URL, USERNAME, PASSWORD, INVALID_USERNAME, INVALID_PASSWORD)

class TestLogin:
    def test_login(self, setup_login):
        setup_login.login(USERNAME, PASSWORD)       
        expect(setup_login.page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
        setup_login.page.wait_for_timeout(5000)
        page_title = setup_login.page.title()
        assert page_title == "OrangeHRM"


