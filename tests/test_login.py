
from playwright.sync_api import Page, expect


def test_login_page(page: Page):

    page.goto("https://www.saucedemo.com/")

    # Enter username
    page.locator("#user-name").fill("standard_user")

    # Enter password
    page.locator("#password").fill("secret_sauce")

    # Click login
    page.locator("#login-button").click()

    # Verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
#normal


def test_invalid_login(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill("invalid_user")
    page.locator("#password").fill("invalid_password")
    page.locator("#login-button").click()

    expect(page.locator("[data-test='error']")).to_contain_text(
        "Username and password do not match"
    )