from playwright.sync_api import Page, expect
from pages.login_page import login_pageorange 

def test_login_orange(page: Page):

    login = login_pageorange(page)
    login.open_orange()

    # expect(page.url("https://www.orangehealth.in/"))

    page.locator("//span[@class='oui-typography oui-typography--transform-none oui-typography--size-18 oui-typography--weight-600 oui-typography--line-height-22 oui-typography--decoration-none oui-text-ink-900'][normalize-space()='Tests']").click()
    page.wait_for_timeout(5000)
    
    # product1 = page.locator("//a[@href='/lab-test-bangalore/vitamin-d']").filter(has_text="Vitamin D, Total")
    # product1.click()
    # page.wait_for_timeout(5000)
    # product2 = page.locator("//a[@href='/lab-test-bangalore/ferritin']").filter(has_text="Ferritin")
    # product2.scroll_into_view_if_needed()
    # expect(product2).to_be_visible()
    # product2.click()
    # page.wait_for_timeout(5000)
    # # page.go_back()    
    # # card2 = page.locator('.sku-card').filter(has_text="Vitamin D, Total")
    # # card2.get_by_role("button", name="Add").click()
    # # card3 = page.locator('.sku-card ').filter(has_text="Ferritin")
    # # card3.get_by_role("button", name="Add").click()

    # # page.wait_for_timeout(5000)
    # # page.locator("//button[@aria-label='Cart, 0 items']").click()
    # # page.locator("//span[@class='oui-typography oui-typography--transform-none oui-typography--size-14 oui-typography--weight-500 oui-typography--line-height-18 oui-typography--decoration-none oui-text-ink-white']").click()
    
    # # expect(page).to_have_title("Who is getting tested?")
    # page.wait_for_timeout(5000)
    # #  
    # python -m pytest test_login_orange_test.py --headed
