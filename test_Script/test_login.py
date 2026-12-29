import allure
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from test_data.login_data import (
    INVALID_LOGIN_ERROR,
    INVALID_PASSWORD,
    INVALID_USERNAME,
    INVENTORY_URL,
    VALID_PASSWORD,
    VALID_USERNAME,
)


@allure.feature("Login")
@allure.title("Successful login")
def test_login_page(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    expect(page).to_have_url(INVENTORY_URL)


@allure.feature("Login")
@allure.title("Login fails with invalid credentials")
def test_invalid_login(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(INVALID_USERNAME, INVALID_PASSWORD)

    expect(login_page.error_message).to_contain_text(INVALID_LOGIN_ERROR)
