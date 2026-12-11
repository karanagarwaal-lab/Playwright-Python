from playwright.sync_api import Page, expect

def test_rpa_challenge(page: Page):
    page.goto("https://rpachallenge.com/")
    
    first_name_label = page.locator("//label[normalize-space()='First Name']")
    expect(first_name_label).to_have_text("First Name")
    page.locator("//label[normalize-space()='First Name']/following-sibling::input").fill("John")
    
    last_name_label = page.locator("//label[normalize-space()='Last Name']")
    expect(last_name_label).to_have_text("Last Name")
    page.locator("//label[normalize-space()='Last Name']/following-sibling::input").fill("Doe")

    email_label = page.locator("//label[normalize-space()='Email']")
    expect(email_label).to_have_text("Email")
    page.locator("//label[normalize-space()='Email']/following-sibling::input").fill("john.doe@example.com")

    phone_number_label = page.locator("//label[normalize-space()='Phone Number']")
    expect(phone_number_label).to_have_text("Phone Number")
    page.locator("//label[normalize-space()='Phone Number']/following-sibling::input").fill("123-456-7890")

    company_label = page.locator("//label[normalize-space()='Company Name']")
    expect(company_label).to_have_text("Company Name")
    page.locator("//label[normalize-space()='Company Name']/following-sibling::input").fill("Example Inc.")

    address_label = page.locator("//label[normalize-space()='Address']")
    expect(address_label).to_have_text("Address")
    page.locator("//label[normalize-space()='Address']/following-sibling::input").fill("123 Main St")

    role_in_company_label = page.locator("//label[normalize-space()='Role in Company']")
    expect(role_in_company_label).to_have_text("Role in Company")
    page.locator("//label[normalize-space()='Role in Company']/following-sibling::input").fill("Software Engineer")

    page.wait_for_timeout(3000)
    page.locator("//input[@value='Submit']").click()
    page.wait_for_timeout(3000)

