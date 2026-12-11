import re

from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page):
        self.page = page
  
    def open_url(self, base_url):   
        self.page.goto(base_url)
    
    def login (self, username, password):
        self.page.locator("input[name='username']").fill(username)
        self.page.locator("input[name='password']").fill(password)
        self.page.get_by_role("button", name="Login").click()

    def verify_successful_login(self):
        expect(self.page).to_have_url(re.compile(r".*/dashboard(?:/.*)?"))

    def verify_invalid_login(self):
        expect(
            self.page.locator("div[role='alert']")
        ).to_have_text("Invalid credentials")
   

class loginPagedemo:
    def __init__(self, page: Page):
        self.page = page
        self.Username = page.locator("#user-name")
        self.Password = page.locator("#password")
        self.Login_button = page.locator("#login-button")

    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def login_demo(self, username: str, password: str):
        self.Username.fill(username)
        self.Password.fill(password)
        self.Login_button.click()
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")

class loginform:
    def __init__(self, page: Page):
       self.page = page

    def open_form(self):
        self.page.goto("https://practice-automation.com/form-fields/")  

class login_pageorange:
    def __init__(self, page: Page):
        self.page = page

    def open_orange(self):
        self.page.goto("https://www.orangehealth.in")


