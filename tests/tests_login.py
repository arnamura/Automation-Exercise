from pages.globalpage import GlobalPage
from data.data import LOGIN_DATA
from utils.config import URL
from playwright.sync_api import expect

def test_login_valid_user(page):
    page.goto(URL)
    global_page = GlobalPage(page)
    global_page.click_login()
    page.fill("input[data-qa='login-email']", LOGIN_DATA["valid_user"]["email"])
    page.fill("input[data-qa='login-password']", LOGIN_DATA["valid_user"]["password"])
    page.locator("button[data-qa='login-button']").click()
    page.wait_for_timeout(6000)
    expect(page.locator("a[href='/logout']")).to_be_visible()

def test_login_invalid_user(page):
    page.goto(URL)
    global_page = GlobalPage(page)
    global_page.click_login()
    page.fill("input[data-qa='login-email']", LOGIN_DATA["invalid_user"]["email"])
    page.fill("input[data-qa='login-password']", LOGIN_DATA["invalid_user"]["password"])
    page.locator("button[data-qa='login-button']").click()
    page.wait_for_timeout(6000)
    expect(page.locator("p:has-text('Your email or password is incorrect!')")).to_be_visible()




