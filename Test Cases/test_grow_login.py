from playwright.sync_api import Page, expect

def test_valid_login(page: Page):
    page.goto("https://groww.in/stocks/user/explore")
    page.wait_for_timeout(3000)
    page.locator("//input[@id='login_email1']").fill("karanagarwaal@gmail.com")
    page.wait_for_timeout(3000)
    page.locator("//div[@class='rightSide_rightSideContainer__2nfY9 valign-wrapper']//div//img[@alt='Profile Avatar']").click()
    page.wait_for_timeout(3000)
    page.locator("//div[@class='rightSide_rightSideContainer__2nfY9 valign-wrapper']//div//div//div//div//div//div//div//div//div//div//div//button[@class='css-1q0g3z8']").click()
    page.wait_for_timeout(3000)
    page.locator("//div[normalize-space()='Stocks P&L']").click()
    page.wait_for_timeout(3000)
    view_button = page.locator("//div[@class='css-1q0g3z8']//div//div//div//div//div//div//div//div//div//div//button[@class='css-1q0g3z8']")
    view_button.click()
