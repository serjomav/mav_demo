from mav_demo.ui.Pages_and_Locators.Locators.TopBarLocators import TopBarLocators
from mav_demo.ui.SeleniumExtended import SeleniumExtended

class TopBar(TopBarLocators):

    def __init__(self, driver):
        self.driver = driver
        self.sl = SeleniumExtended(self.driver)

    def go_to_home(self):
        
        """
        Goes to home page.
        """

        self.sl.wait_and_click(self.HOME_BUTTON)

    def go_to_middle_cart(self):
        
        """
        Goes to cart page (Top middle button).
        """

        self.sl.wait_and_click(self.MIDDLE_CART_BUTTON)

    def go_to_checkout(self):
        
        """
        Goes to checkout page.
        """

        self.sl.wait_and_click(self.CHECKOUT_BUTTON)

    def go_to_my_account(self):
       
        """
        Goes to my account page.
        """

        self.sl.wait_and_click(self.MY_ACCOUNT_BUTTON)

    def input_into_search_field(self, text):
        
        """
        Inputs text in the search field.
        """

        self.sl.wait_and_input_text(self.SEARCH_FIELD, text)

    def check_cart_has_exact_items(self, text):
       
        """
        Checks that the cart in the top right has certain amount of items.
        """

        self.sl.wait_for_element_to_have_text(self.RIGHT_CART_ITEMS, text)

    def go_to_right_cart(self):
       
        """
        Goes to cart page (Top right button).
        """
        
        self.sl.wait_and_click(self.RIGHT_CART_BUTTON)

        