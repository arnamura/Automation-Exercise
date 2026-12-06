class locators:
    fieldSearch = "[name='search']"
    buttonSearch = "#submit_search"
    product_name_label = ".productinfo p"
    select_product_byname = "//p[normalize-space()='{0}']/ancestor::div[@class='product-image-wrapper']//a[contains(@href, '/product_details/')]"
    product_details_name = ".product-information h2"