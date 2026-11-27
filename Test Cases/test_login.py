
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

def test_login(page: Page):

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.locator("button[type='submit']").click()
    page.wait_for_timeout(5000)

    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    page.wait_for_timeout(5000)

    page.get_by_role("link", name="Admin").click()

    page.wait_for_timeout(10000)
    #  python -m pytest test_login.py --headed