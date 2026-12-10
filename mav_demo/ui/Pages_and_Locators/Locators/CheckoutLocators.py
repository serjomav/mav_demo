from selenium.webdriver.common.by import By

class CheckoutLocators:
    EMAIL_INPUT = (By.ID, "email")
    NAME_INPUT = (By.ID, "shipping-first_name")
    LASTNAME_INPUT = (By.ID, "shipping-last_name")
    ADDRESS_INPUT = (By.ID, "shipping-address_1")
    CITY_INPUT = (By.ID, "shipping-city")
    COUNTRY_INPUT = (By.ID, "shipping-state")
    POSTCODE_INPUT = (By.ID, "shipping-postcode")
    ADD_NOTE_CHECKBOX = (By.ID, "checkbox-control-2")
    ADD_NOTE_INPUT = (By.CSS_SELECTOR, "textarea.wc-block-components-textarea")
    PLACE_ORDER_BUTTON = (By.CSS_SELECTOR, "div > button.wc-block-components-button ")
    ORDER_RECEIVED = (By.CSS_SELECTOR, "header.entry-header > h1.entry-title")
    ORDER_ID = (By.CSS_SELECTOR, "div.woocommerce-order > ul > li.order > strong")