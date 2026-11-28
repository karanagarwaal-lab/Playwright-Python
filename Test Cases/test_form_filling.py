from playwright.sync_api import Page, expect
from pages.login_page import loginform

def test_complete_form(page: Page):
    login = loginform(page)
    login.open_form()

    page.get_by_role("textbox", name="Name").fill("Karan")
    page.get_by_role("textbox", name="Password").fill("password123")

    page.get_by_label("Coffee").check()
    page.get_by_label("Blue").check()

    page.locator("#automation").select_option(label="Yes")

    # # Choose a tool from the tools dropdown
    # page.get_by_label("Automation tools").select_option(label="Playwright")

    email = page.locator("#email")
    message = page.locator("#message")
    email.fill("karan@example.com")
    message.fill("This form was filled with Playwright.")
    expect(email).to_have_value("karan@example.com")
    expect(message).to_have_value("This form was filled with Playwright.")

    # Keep the form visible so the entered values can be inspected before submission.
    page.wait_for_timeout(10000)

    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("#submit-btn").click()

    page.wait_for_timeout(3000)
