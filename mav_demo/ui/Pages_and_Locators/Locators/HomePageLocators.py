from selenium.webdriver.common.by import By

class HomePageLocators:

    TOP_SELECT_SORT = (By.NAME, "orderby")
    ANY_PRODUCT = (By.CSS_SELECTOR, "li.product > a.woocommerce-LoopProduct-link")
    PRODUCT_ALBUM = (By.CSS_SELECTOR, "li.post-26 > a.woocommerce-LoopProduct-link")
    PRODUCT_BEANIE = (By.CSS_SELECTOR, "li.post-18 > a.woocommerce-LoopProduct-link")
    PRODUCT_BELT = (By.CSS_SELECTOR, "li.post-19 > a.woocommerce-LoopProduct-link")
    PRODUCT_CAP = (By.CSS_SELECTOR, "li.post-20 > a.woocommerce-LoopProduct-link")
    TOP_PAGE_NUMBERS = (By.CSS_SELECTOR, "nav.woocommerce-pagination:nth-child(4) > ul.page-numbers > li")
    TOP_NEXT_PAGE = (By.CSS_SELECTOR, "nav.woocommerce-pagination:nth-child(4) > ul.page-numbers > li:nth-child(3)")
    ANY_ADD_TO_CART = (By.CSS_SELECTOR, "li.product > a.button")
    ALBUM_ADD_TO_CART = (By.CSS_SELECTOR, 'li.product > a.button[data-product_id="26"]')
    BEANIE_ADD_TO_CART = (By.CSS_SELECTOR, 'li.product > a.button[data-product_id="18"]')
    BELT_ADD_TO_CART = (By.CSS_SELECTOR, 'li.product > a.button[data-product_id="19"]')
    CAP_ADD_TO_CART = (By.CSS_SELECTOR, 'li.product > a.button[data-product_id="20"]')

    @staticmethod
    def product_by_name(name):
        return (By.XPATH, f'//li[contains(@class,"product")][.//h2[.//h2[text() = "{name}"]]')

    @staticmethod
    def add_to_cart_by_name(name):
        return (By.XPATH, f'//li[contains(@class,"product")][.//h2[text() = "{name}"]]//a[contains(@class,"add_to_cart_button")]')