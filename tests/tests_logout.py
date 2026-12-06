from pages.globalpage import GlobalPage
from playwright.sync_api import expect

def test_logout(page, login):
    global_page = GlobalPage(page)
    global_page.click_logout()
    page.wait_for_timeout(1000)
    expect(page.locator("a[href='/login']")).to_be_visible()

def test_logout_without_login(page):
    global_page = GlobalPage(page)
    page.wait_for_timeout(1000)
    tombol = global_page.validate_button_not_present()
    expect(tombol).not_to_be_visible()