from playwright.sync_api import Page, expect
from pages.login_page import loginPagedemo

def test_login(page: Page):
    login=loginPagedemo(page)
    login.navigate()
    login.login_demo(username="standard_user", password="secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    products = page.locator('.inventory_item').filter(has_text="Sauce Labs Backpack")
    products.get_by_role("button", name="Add to cart").click()
    products = page.locator('.inventory_item').filter(has_text="Test.allTheThings() T-Shirt (Red)")
    products.get_by_role("button", name="Add to cart").click()

    page.locator("//a[@class='shopping_cart_link']").click()
    page.get_by_role("button", name="Checkout").click()
    page.wait_for_timeout(5000)
    page.locator("//input[@id='first-name']").fill("John")
    page.locator("//input[@id='last-name']").fill("Doe")    
    page.locator("//input[@id='postal-code']").fill("12345")
    page.locator("//input[@id='continue']").click()

    page.wait_for_timeout(5000)
    page.locator("//button[@id='finish']").click()
    page.wait_for_timeout(3000)
    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")
    page.locator("//button[@id='back-to-products']").click()
    page.wait_for_timeout(5000)
    #  python -m pytest test_login1.py --headed