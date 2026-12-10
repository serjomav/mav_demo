from selenium.webdriver.common.by import By

class CartLocators:
    ADD_COUPONS_BUTTON = (By.CSS_SELECTOR, "div.wc-block-components-panel__button")
    INPUT_COUPON_FIELD = (By.ID, "wc-block-components-totals-coupon__input-coupon")
    APPLY_COUPON_BUTTON = (By.CSS_SELECTOR, "button.wc-block-components-button")
    PROCEED_TO_CHECKOUT_BUTTON = (By.CSS_SELECTOR, "div > a.wc-block-components-button")
    PRODUCTS_IN_CART_TABLE = (By.CSS_SELECTOR, "table > tbody > tr.wc-block-cart-items__row:not([aria-label='Loading products in cart…'])")
    COUPON_ADDED = (By.CSS_SELECTOR, 'div > ul > li > span.wc-block-components-chip__text')
    
