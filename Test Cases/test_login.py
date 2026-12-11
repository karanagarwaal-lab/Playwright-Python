from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page
from pages import login_page
from config import (BASE_URL, USERNAME, PASSWORD, INVALID_USERNAME, INVALID_PASSWORD)

def test_valid_login(setup_login):
        setup_login.login(USERNAME, PASSWORD)
        setup_login.verify_successful_login()    
def verify_successful_login(self):
       expect(self.page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
   
def test_invalid_login(setup_login):
        setup_login.login(INVALID_USERNAME, INVALID_PASSWORD)
        setup_login.verify_invalid_login()

def verify_invalid_login(self):
          expect(self.page.locator("div[role='alert']")).to_have_text("Invalid credentials")
          