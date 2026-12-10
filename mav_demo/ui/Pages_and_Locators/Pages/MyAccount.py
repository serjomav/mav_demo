from mav_demo.ui.Pages_and_Locators.Locators.MyAccountLocators import MyAccountLocatorsOut
from mav_demo.ui.Pages_and_Locators.Locators.MyAccountLocators import MyAccountLocatorsIn
from mav_demo.ui.SeleniumExtended import SeleniumExtended
from mav_demo.helpers.config_helpers import get_base_url
from selenium.common.exceptions import TimeoutException

class MyAccountOut(MyAccountLocatorsOut):

    endpoint = "/my-account"

    def __init__(self, driver):
        self.driver = driver
        self.sl = SeleniumExtended(self.driver)

    def go_to_my_account(self):
        """
        Goes to the My account page URL.
        """

        base_url = get_base_url()
        my_account_url = base_url + self.endpoint
        self.driver.get(my_account_url)

    def input_login_username(self, text):
        """
        Inputs text in login username field.
        """

        self.sl.wait_and_input_text(self.LOGIN_USERNAME, text)

    def input_login_password(self, text):
        """
        Inputs text in login password field.
        """

        self.sl.wait_and_input_text(self.LOGIN_PASSWORD, text)

    def click_log_in_button(self):
        """
        Clicks Log in button.
        """

        self.sl.wait_and_click(self.LOG_IN_BUTTON)

    def input_register_email(self, text):
        """
        Inputs text in registration email field.
        """

        self.sl.wait_and_input_text(self.REGISTER_EMAIL, text)

    def input_register_password(self, text):
        """
        Inputs text in registration password field.
        """

        self.sl.wait_and_input_text(self.REGISTER_PASSWORD, text)

    def click_register_button(self):
        """
        Clicks Register button.
        """

        self.sl.wait_and_click(self.REGISTER_BUTTON)

    def check_error_message(self):
        """
        Returns True if error message visible. False if not visible.
        """
        try:
            self.sl.wait_for_element_to_be_visible(self.ERROR_MESSAGE)
            return True
        except TimeoutException:
            return False

    def get_error_message_text(self):
        """
        Checks the text of the error message.
        """

        return self.sl.wait_and_get_text(self.ERROR_MESSAGE)

    def check_error_message_text(self, text):
        """
        Checks the error message text to be as expected.
        """

        self.sl.wait_for_element_to_have_text(self.ERROR_MESSAGE, text)


class MyAccountIn(MyAccountLocatorsIn):

    endpoint = "/my-account"

    def __init__(self, driver):
        self.driver = driver
        self.sl = SeleniumExtended(self.driver)

    def go_to_my_account(self):
        """
        Goes to the My account page URL.
        """

        base_url = get_base_url()
        my_account_url = base_url + self.endpoint
        self.driver.get(my_account_url)

    def check_if_logged_in(self):
        """
        Returns True if Log out button visible. False if not visible.
        """
        try:
            self.sl.wait_for_element_to_be_visible(self.LOGOUT_BUTTON)
            return True
        except TimeoutException:
            return False
        

    def log_out(self):
        """
        Logs out from account.
        """

        self.sl.wait_and_click(self.LOGOUT_BUTTON)
