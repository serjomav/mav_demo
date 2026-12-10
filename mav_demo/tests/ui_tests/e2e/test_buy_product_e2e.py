import pytest
from mav_demo.helpers.db_helpers import get_order_from_db
from mav_demo.helpers.general_helpers import DataGenerators
from mav_demo.ui.Pages_and_Locators.Pages.TopBar import TopBar
from mav_demo.ui.Pages_and_Locators.Pages.HomePage import HomePage
from mav_demo.ui.Pages_and_Locators.Pages.Cart import Cart
from mav_demo.ui.Pages_and_Locators.Pages.Checkout import Checkout




@pytest.mark.usefixtures('driver')
@pytest.mark.e2e
class TestE2EUnregisteredUser:
    
    """
    E2E tests for an unregistered user.
    """

    def test_buy_product(self, data, config):
        top_bar = TopBar(self.driver)
        home = HomePage(self.driver)
        cart = Cart(self.driver)
        checkout = Checkout(self.driver)

        home.go_to_home_page()

        home.add_album_to_cart()
        home.add_beanie_to_cart()
        home.add_belt_to_cart()

        top_bar.check_cart_has_exact_items("3 items")
        top_bar.go_to_right_cart()

        cart.click_add_coupon_button()
        coupon = config.FREE_COUPON
        cart.input_coupon(coupon)
        cart.click_apply_coupon()
        cart.check_coupon_is_applied(coupon.lower())
        cart.verify_amount_of_products_in_cart(3)
        cart.proceed_to_checkout()

        email = data.random_email(length=8)
        name = data.random_word("capitalize")
        lastname = data.random_word("capitalize", 10)
        address = data.random_word("capitalize", 4) + ", " + data.random_word("capitalize", 8)
        city = data.random_word("capitalize", 4)
        country = data.random_word("capitalize")
        postcode = data.random_numbers()

        
        checkout.input_email(email)
        checkout.input_name(name)
        checkout.input_lastname(lastname)
        checkout.input_address(address)
        checkout.input_city(city)
        checkout.input_country(country)
        checkout.input_postcode(postcode)
        checkout.check_add_note()
        checkout.input_note("Hey this is a note for my order! It's an automated test!")
        checkout.place_order()
        checkout.check_if_order_is_recieved("Order received")

        order_id = checkout.get_order_id()
        db_order = get_order_from_db(order_id)
        assert db_order, f"Order by the id {order_id} was not found in the DB!"
        





