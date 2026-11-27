
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

def test_login(page: Page):

    page.goto("https://www.saucedemo.com/")
  
    page.locator("//input[@id='user-name']").fill("standard_user")
    page.locator("//input[@id='password']").fill("secret_sauce")
    page.locator("//input[@id='login-button']").click()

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
    expect(page.locator("//h2[@class='complete-header']")).to_have_text("THANK YOU FOR YOUR ORDER")
    page.get_by_role("link", name="Back Home").click()
    page.wait_for_timeout(5000)
    #  python -m pytest test_login1.py --headed