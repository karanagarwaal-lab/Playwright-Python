import re
from unicodedata import name
from playwright.sync_api import Page, expect

class LoginPage:
    
    def __init__(self, page: Page):
        self.page = page
        self.Username = page.get_by_role("textbox", name="Username")
        self.Password = page.get_by_role("textbox", name="Password")
        self.Login_button = page.get_by_role("button", name="Login")

    def open(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self, username, password):
        self.Username.fill(username)
        self.Password.fill(password)
        self.Login_button.click()
        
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


