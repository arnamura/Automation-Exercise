from playwright.sync_api import expect
from locators.product import locators

class ProductPage:
    def __init__(self, page):
        self.page = page

    def verify_product_visible(self, product_name: str):
        product = self.page.locator(locators.product_name_label).filter(has_text=product_name)
        return product

    def verify_product_not_visible(self, product_name: str):
        product = self.page.locator(locators.product_name_label).filter(has_text=product_name)
        return product

    def click_view_product(self, product_name: str):
        self.page.locator(locators.select_product_byname.format(product_name)).click()

    def search_product(self, product_name: str):
        self.page.locator(locators.fieldSearch).fill(product_name)
        self.page.locator(locators.buttonSearch).click()

    def validate_product_name(self, expected_product: str):
        product_name = self.page.locator(locators.product_details_name)
        return product_name