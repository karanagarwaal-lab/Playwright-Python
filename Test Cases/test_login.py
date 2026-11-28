from playwright.sync_api import Page, expect
from pages import login_page

def test_valid_login(page: Page):
    login = login_page.LoginPage(page)
    login.open()
    login.login(username="Admin", password="admin123")

    expect(page).to_have_url("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    page.wait_for_timeout(5000)

    page.get_by_role("link", name="Admin").click()

    page.wait_for_timeout(10000)
    #  python -m pytest test_login.py --headed
