from selenium.webdriver.common.by import By

class MyAccountLocatorsOut:

    LOGIN_USERNAME = (By.ID, 'username')
    LOGIN_PASSWORD = (By.ID, 'password')
    LOG_IN_BUTTON = (By.CSS_SELECTOR, 'button.button[name="login"]')
    REGISTER_EMAIL = (By.ID, 'reg_email')
    REGISTER_PASSWORD = (By.ID, 'reg_password')
    REGISTER_BUTTON = (By.CSS_SELECTOR, 'button.button[name="register"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'div.woocommerce > ul.woocommerce-error')

class MyAccountLocatorsIn:

    LOGOUT_BUTTON = (By.CSS_SELECTOR, 'li.woocommerce-MyAccount-navigation-link--customer-logout')