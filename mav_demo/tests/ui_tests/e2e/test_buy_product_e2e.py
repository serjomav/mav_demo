import pytest
from mav_demo.helpers.db_helpers import get_order_from_db
from mav_demo.ui.Pages_and_Locators.Pages.TopBar import TopBar
from mav_demo.ui.Pages_and_Locators.Pages.HomePage import HomePage
from mav_demo.ui.Pages_and_Locators.Pages.Cart import Cart
from mav_demo.ui.Pages_and_Locators.Pages.Checkout import Checkout




@pytest.mark.usefixtures('driver')
@pytest.mark.e2e
@pytest.mark.ui
class TestE2EUnregisteredUser:
    
    """
    E2E tests for an unregistered user.
    Adds three items to the cart (later need to add logic to create items via API),
    applies a coupon, fills the checkout form and makes order.
    After checking the order is in the DB deletes it via API.
    """

    def test_buy_product(self, data, config, cleanup_orders):
        top_bar = TopBar(self.driver)
        home = HomePage(self.driver)
        cart = Cart(self.driver)
        checkout = Checkout(self.driver)

        #go to the home page URL
        home.go_to_home_page()

        #add certain items to the cart
        home.add_album_to_cart()
        home.add_beanie_to_cart()
        home.add_belt_to_cart()

        #wait for cart to update contents and go inside
        top_bar.get_cart_items_amount("3 items")
        top_bar.go_to_right_cart()

        #add the coupon for 100% discount
        cart.click_add_coupon_button()
        coupon = config.FREE_COUPON
        cart.input_coupon(coupon)
        cart.click_apply_coupon()

        #check that the coupon worked
        assert cart.check_if_coupon_is_applied() == coupon.lower(), "Coupon not applied!"

        #check that there are exactly 3 unique items in the cart
        assert cart.get_amount_of_products_in_cart() == 3, "Expected 3 products in cart"

        #go to checkout
        cart.proceed_to_checkout()

        #fill the checkout form with mostly random words and numbers and place the order
        checkout_data = {
            "email" : data.random_email(length=8),
            "name" : data.random_word("capitalize"),
            "lastname" : data.random_word("capitalize", 10),
            "address" : data.random_word("capitalize", 4) + ", " + data.random_word("capitalize", 8),
            "city" : data.random_word("capitalize", 4),
            "country" : data.random_word("capitalize"),
            "postcode" : data.random_numbers(),
            "note" : "Automated test note."
        }
        checkout.fill_checkout_form(**checkout_data)
        checkout.place_order()

        #get the order id from the checkout page and check if that id is in the DB
        order_id = int(checkout.get_order_id())
        cleanup_orders.append(order_id)
        db_order = get_order_from_db(order_id)
        assert db_order, f"Order by the id {order_id} was not found in the DB!"