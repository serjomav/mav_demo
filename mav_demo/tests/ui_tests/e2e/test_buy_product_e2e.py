import pytest
import allure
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
    """

    allure.title("Making an order E2E scenario.")
    def test_buy_product(self, spawn_products, spawn_coupons, data, cleanup_orders):
        """
        Adds three items to the cart (later need to add logic to create items via API),
        applies a coupon, fills the checkout form and makes order.
        After checking the order is in the DB deletes it via API.
        """

        top_bar = TopBar(self.driver)
        home = HomePage(self.driver)
        cart = Cart(self.driver)
        checkout = Checkout(self.driver)
        products = spawn_products(3)
        coupon = spawn_coupons(1)[0]["code"]


        with allure.step("Go to home page"):
            home.go_to_home_page()

        with allure.step("Sort products"):
            home.sort_items("Sort by latest")

        with allure.step("Add products to cart"):
            for product in products:
                home.add_product_to_cart_by_name(product["name"])

        with allure.step("Check that cart updated and go inside"):
            top_bar.get_cart_items_amount("3 items")
            top_bar.go_to_right_cart()

        with allure.step("Add the coupon and apply it"):
            cart.click_add_coupon_button()
            cart.input_coupon(coupon)
            cart.click_apply_coupon()

        with allure.step("Make sure correct coupon was applied"):
            assert cart.check_if_coupon_is_applied() == coupon.lower(), "Coupon not applied!"

        with allure.step("Make sure there are three products in the cart"):
            assert cart.get_amount_of_products_in_cart() == 3, "Expected 3 products in cart"

        with allure.step("Go to checkout"):
            cart.proceed_to_checkout()

        with allure.step("Fill the checkout form with a note attached and place the order"):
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

        with allure.step("Check if the order was saved in the DB"):
            order_id = int(checkout.get_order_id())
            cleanup_orders.append(order_id)
            db_order = get_order_from_db(order_id)
            assert db_order, f"Order by the id {order_id} was not found in the DB!"