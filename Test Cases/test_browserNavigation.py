from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

def test_login(page: Page):

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.locator("//p[@class='oxd-text oxd-text--p orangehrm-login-forgot-header']").click()
    page.go_back()
    page.go_forward()
    page.wait_for_timeout(5000)
    page.reload()
    page.wait_for_timeout(5000)

# python -m pytest test_browserNavigation.py --headed