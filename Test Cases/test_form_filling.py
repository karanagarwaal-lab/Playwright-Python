from playwright.sync_api import Page, expect

def test_complete_form(page: Page):
    page.goto("https://practice-automation.com/form-fields/")

    page.get_by_role("textbox", name="Name").fill("Karan")
    page.get_by_role("textbox", name="Password").fill("password123")

    # Choose one drink and one color
    page.get_by_label("Coffee").check()
    page.get_by_label("Blue").check()

    # Choose an answer from the automation dropdown
    page.locator("#automation").select_option(label="Yes")

    # # Choose a tool from the tools dropdown
    # page.get_by_label("Automation tools").select_option(label="Playwright")

    page.locator("#email").fill("karan@example.com")
    page.locator("#message").fill("This form was filled with Playwright.")

    page.locator("#submit-btn").click()
    page.wait_for_timeout(5000)  # Wait for the submission to complete
    
    # page.once("dialog", lambda dialog: dialog.accept())
  
    # # Verify the submission result
    # expect(page.get_by_text("Thank you for your response.")).to_be_visible()