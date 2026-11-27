# from playwright.sync_api import Page, expect


# def test_dropdown_selection(page: Page):
#     page.goto("https://practice-automation.com/form-fields/")
#     page.wait_for_timeout(3000)
#     dropdown = page.locator("#automation")
#     dropdown.scroll_into_view_if_needed()
#     expect(dropdown).to_be_visible()
#     page.wait_for_timeout(3000)
#     dropdown = page.locator("#automation")
#     expect(dropdown).to_have_value("default")
#     dropdown.select_option(label="Yes")
#     expect(dropdown.locator("option:checked")).to_have_text("Yes")
#     page.wait_for_timeout(3000)

#     # options = dropdown.locator("option")
#     # expect(options).to_have_count(4)
#     # expected_data = [
#     #     ("default", ""), 
#     #     ("yes", "Yes"),
#     #     ("no", "No"),
#     #     ("undecided", "Undecided")
#     #     ]
#     # for i in range(len(expected_data)):
#     #     expect(options.nth(i)).to_have_value(expected_data[i][0])
                     
       



# #    python -m pytest test_automationdropdown.py --headed 
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("choice", ["Yes", "No", "Undecided"])
def test_automation_dropdown(page: Page, choice: str):
    page.goto("https://practice-automation.com/form-fields/")

    dropdown = page.locator("#automation")
    dropdown.select_option(label=choice)

    expect(dropdown.locator("option:checked")).to_have_text(choice)