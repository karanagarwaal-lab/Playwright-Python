from pathlib import Path

import pytest
from openpyxl import load_workbook
from playwright.sync_api import Page, expect


def read_login_data():
    excel_path = Path(__file__).resolve().parents[1] / "login_data.xlsx"
    workbook = load_workbook(excel_path, read_only=True, data_only=True)

    try:
        sheet = workbook["LoginData"]
        return [
            (row[0], row[1], row[2])
            for row in sheet.iter_rows(min_row=2, values_only=True)
            if row[0] is not None
        ]
    finally:
        workbook.close()

    
@pytest.mark.parametrize("username,password,expected", read_login_data())
def test_login_from_excel(page: Page, username, password, expected):
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)
    page.locator("#login-button").click()

    if expected == "success":
        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )
    else:
        expect(page.locator("[data-test='error']")).to_be_visible()
