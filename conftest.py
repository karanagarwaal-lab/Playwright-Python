import pytest
from pages.login_page import LoginPage
from config import BASE_URL

@pytest.fixture
def setup_login(page):
    login_page = LoginPage(page)
    page.goto(BASE_URL)
    return login_page


