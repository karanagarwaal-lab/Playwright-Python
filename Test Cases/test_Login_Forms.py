from pathlib import Path

import pytest
from openpyxl import load_workbook
from playwright.sync_api import Page, expect


def read_form_data():
    excel_path = Path(__file__).resolve().parents[1] / "login_Forms.xlsx"
    workbook = load_workbook(excel_path, read_only=True, data_only=True)

    try:
        sheet = workbook["FormData"]
        return [
            (row[0], row[1], row[2])
            for row in sheet.iter_rows(min_row=2, values_only=True)
            if row[0] is not None
        ]
    finally:
        workbook.close()


@pytest.mark.parametrize("name,email,message_text", read_form_data())
def test_fill_form_from_excel(page: Page, name, email, message_text):
    page.goto("https://practice-automation.com/form-fields/")

    page.get_by_role("textbox", name="Name").fill(name)
    email_field = page.locator("#email")
    message_field = page.locator("#message")
    page.wait_for_timeout(3000)
    email_field.fill(email)
    message_field.fill(message_text)
    page.wait_for_timeout(3000)
    expect(page.get_by_role("textbox", name="Name")).to_have_value(name)
    expect(email_field).to_have_value(email)
    expect(message_field).to_have_value(message_text)