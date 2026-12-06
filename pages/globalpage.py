from playwright.sync_api import expect
from locators.globalLocator import locators

class GlobalPage:
    def __init__(self, page):
        self.page = page

    def click_logout(self):
        self.page.get_by_text(locators.buttonTabLogout[1]).click()

    def click_login(self):
        self.page.get_by_text(locators.buttonTabLogin[1]).click()

    def click_products(self):
        self.page.get_by_text(locators.buttonTabProducts[1]).click()

    def validate_button_not_present(self):
        tombol =  self.page.get_by_text(locators.buttonTabLogout[1])
        return tombol
