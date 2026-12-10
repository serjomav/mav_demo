from mav_demo.ui.Pages_and_Locators.Locators.CartLocators import CartLocators
from mav_demo.ui.SeleniumExtended import SeleniumExtended
from mav_demo.helpers.config_helpers import get_base_url

class Cart(CartLocators):

    endpoint = "/cart"

    def __init__(self, driver):
        self.driver = driver
        self.sl = SeleniumExtended(self.driver)

    def go_to_cart_page(self):
        
        """
        Goes to the Cart page URL.
        """

        base_url = get_base_url()
        cart_url = base_url + self.endpoint
        self.driver.get(cart_url)

    def verify_amount_of_products_in_cart(self, amount: int):
       
        """
        Verifies that the amount of unique products in the cart is as expected.
        """

        raw_amount = self.sl.wait_for_elements_to_be_visible(self.PRODUCTS_IN_CART_TABLE)
        actual_amount = len(raw_amount)
        assert amount == actual_amount, f"Expected {amount} products, got {actual_amount} products."

    def click_add_coupon_button(self):
        
        """
        Interacts with the coupon button, opening/closing the input field.
        """

        self.sl.wait_and_click(self.ADD_COUPONS_BUTTON)

    def input_coupon(self, text):
        
        """
        Inputs the coupon in to the field.
        """

        self.sl.wait_and_input_text(self.INPUT_COUPON_FIELD, text)

    def click_apply_coupon(self):
        
        """
        Applies the coupon.
        """

        self.sl.wait_and_click(self.APPLY_COUPON_BUTTON)

    def check_coupon_is_applied(self, text):
        
        """
        Checks that there is a coupon with a certain name.
        """

        self.sl.wait_for_element_to_have_text(self.COUPON_ADDED, text)

    def proceed_to_checkout(self):
        
        """
        Proceeds to checkout.
        """
        
        self.sl.wait_and_click(self.PROCEED_TO_CHECKOUT_BUTTON)
