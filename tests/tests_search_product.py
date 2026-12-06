from pages.productpage import ProductPage
from playwright.sync_api import expect
from data.data import PRODUCTS_DATA
from pages.productpage import ProductPage
from pages.globalpage import GlobalPage

def test_search_product(page, login):
    product_page = ProductPage(page)
    global_page = GlobalPage(page)
    product_name = PRODUCTS_DATA["valid_product"]["product_name"]
    global_page.click_products()
    product_page.search_product(product_name)
    product_page.click_view_product(product_name)
    product = product_page.validate_product_name(product_name)
    expect(product.first).to_have_text(product_name)


def test_search_invalid_product(page, login):
    product_page = ProductPage(page)
    global_page = GlobalPage(page)
    product_name = PRODUCTS_DATA["invalid_product"]["product_name"]
    global_page.click_products()
    product_page.search_product(product_name)
    product = product_page.verify_product_not_visible(product_name)
    expect(product.first).not_to_be_visible()