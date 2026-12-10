from selenium.webdriver.common.by import By

class TopBarLocators:
    
    HOME_BUTTON = (By.CSS_SELECTOR, 'div.menu > ul.nav-menu > li:nth-child(1)')
    MIDDLE_CART_BUTTON = (By.CSS_SELECTOR, 'div.menu > ul.nav-menu > li:nth-child(2)')
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, 'div.menu > ul.nav-menu > li:nth-child(3)')
    MY_ACCOUNT_BUTTON = (By.CSS_SELECTOR, 'div.menu > ul.nav-menu > li:nth-child(4)')
    SEARCH_FIELD = (By.ID, 'woocommerce-product-search-field-0')
    RIGHT_CART_BUTTON = (By.ID, 'site-header-cart')
    RIGHT_CART_ITEMS = (By.CSS_SELECTOR, 'ul#site-header-cart span.count')