from playwright.sync_api import Page, expect


def test_alert_handling(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.accept())
    page.get_by_text("Click for JS Alert").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")

def test_confirm_handling(page: Page):
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")
        page.wait_for_timeout(5000)
        page.once("dialog", lambda dialog: dialog.accept())
        page.get_by_text("Click for JS Confirm").click()
        page.wait_for_timeout(5000)
        expect(page.locator("#result")).to_have_text("You clicked: Ok")

def test_confirm_cancel_handling(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.get_by_text("Click for JS Confirm").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#result")).to_have_text("You clicked: Cancel")    
    

def test_prompt_handling(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.accept("Karan"))
    page.get_by_text("Click for JS Prompt").click()
    page.wait_for_timeout(5000)
    expect(page.locator("#result")).to_have_text("You entered: Karan")



    

  
#    python -m pytest test_alertshandling.py --headed