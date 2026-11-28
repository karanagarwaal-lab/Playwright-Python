from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_login_source(page: Page):

    login = LoginPage(page)
    login.open()
    
    page.locator("//p[@class='oxd-text oxd-text--p orangehrm-login-forgot-header']").click()
    page.go_back()
    page.go_forward()
    page.wait_for_timeout(5000)
    page.reload()
    page.wait_for_timeout(5000)

# python -m pytest test_browserNavigation.py --headed