"""
conftest.py for both UI and API tests.
"""
import os
import pytest
from dotenv import load_dotenv
from mav_demo.api.client import WooCommerceClient
from mav_demo.helpers.general_helpers import DataGenerators
from mav_demo.configs.general_configs import GeneralConfig

load_dotenv()

# ------------------------------------------------
# ------------------------------------------------
# ----------------- Data section -----------------
# ------------------------------------------------
# ------------------------------------------------

@pytest.fixture
def data():
    """
    Fixture for generating random data.
    """
    return DataGenerators()

@pytest.fixture
def config():
    """
    Fixture with general configuration.
    """
    return GeneralConfig()

@pytest.fixture
def test_user():
    """
    Fixture for getting valid user credentials.
    """
    username = os.environ.get("TEST_USER")
    password = os.environ.get("TEST_PASS")
    if not (username and password):
        pytest.fail("TEST_USER and TEST_PASS must be set in .env!")
    return {"username": username, "password": password}

# -----------------------------------------------
# -----------------------------------------------
# ----------------- API section -----------------
# -----------------------------------------------
# -----------------------------------------------

@pytest.fixture
def api_client():
    """
    Fixture for API client with basic API methods for main endpoints.
    """
    return WooCommerceClient()

# -------------------------------------------
# -------------------------------------------
# ----------------- Coupons -----------------
# -------------------------------------------
# -------------------------------------------

@pytest.fixture
def spawn_coupons(data, api_client, cleanup_coupons):
    """
    Factory fixture for creating coupons via API.
    """
    def _spawn(amount: int = 1):
        coupons = []
        for _ in range(amount):
            payload = {"code" : "test_" + data.random_word("lowercase", 5),
                    "amount" : "100.00",
                    "discount_type" : "percent"
                    }
            response = api_client.create_coupon(payload)
            assert response.status_code in (200, 201), f"Coupon creation failed! Response status code: {response.status_code}."
            coupon = response.json()
            coupons.append(coupon)
            cleanup_coupons.append(coupon["id"])
        return coupons
    return _spawn

@pytest.fixture
def cleanup_coupons(api_client):
    """
    Fixture for deleting a coupon via API after tests.
    """

    coupons_ids = []
    yield coupons_ids
    for c_id in coupons_ids:
        response = api_client.delete_coupon(c_id)
        if response.status_code not in (200, 404, 410):
            print(f"Failed to delete coupon with id '{c_id}'. Code: {response.status_code}, Text: {response.text}.")

# ---------------------------------------------
# ---------------------------------------------
# ----------------- Customers -----------------
# ---------------------------------------------
# ---------------------------------------------

@pytest.fixture
def spawn_customers(data, api_client, cleanup_customers):
    """
    Factory fixture for creating customers via API.
    """
    def _spawn(amount: int = 1):
        customers = []
        for _ in range(amount):
            password = data.random_pass("mashup", 6)
            payload = {"email" : data.random_email(),
                       "first_name" : data.random_word("capitalize", 5),
                       "last_name" : data.random_word("capitalize", 8),
                       "password" : password
                       }
            response = api_client.create_customer(payload)
            assert response.status_code in (200, 201), f"Customer creation failed! Response status code: {response.status_code}."
            customer = response.json()
            customer["_password"] = password
            customers.append(customer)
            cleanup_customers.append(customer["id"])
        return customers
    return _spawn

@pytest.fixture
def cleanup_customers(api_client):
    """
    Fixture for deleting a customer via API after tests.
    """

    customers_ids = []
    yield customers_ids
    for c_id in customers_ids:
        response = api_client.delete_customer(c_id)
        if response.status_code not in (200, 404, 410):
            print(f"Failed to delete customer with id '{c_id}'. Code: {response.status_code}, Text: {response.text}.")

# ------------------------------------------
# ------------------------------------------
# ----------------- Orders -----------------
# ------------------------------------------
# ------------------------------------------

@pytest.fixture
def spawn_orders(spawn_products, data, api_client, cleanup_orders):
    """
    Factory fixture for creating orders via API.
    """
    def _spawn(amount: int = 1):
        orders = []
        for _ in range(amount):
            product = spawn_products(1)[0]
            payload = {"payment_method": "bacs",
                       "billing": {
                                   "first_name": f"Test_{data.random_word('lowercase', 3)}",
                                   "last_name": f"User_{data.random_word('lowercase', 3)}",
                                   "email": data.random_email()
                                    },
                       "line_items": [{"product_id": product["id"], "quantity": 1}]
                        }
            response = api_client.create_order(payload)
            assert response.status_code in (200, 201), f"Order creation failed! Response status code: {response.status_code}."
            order = response.json()
            orders.append(order)
            cleanup_orders.append(order["id"])
        return orders
    return _spawn
            
@pytest.fixture
def cleanup_orders(api_client):
    """
    Fixture for deleting an order via API after tests.
    """
    order_ids = []
    yield order_ids
    for o_id in order_ids:
        response = api_client.delete_order(o_id)
        if response.status_code not in (200, 404, 410):
            print(f"Failed to delete order with id '{o_id}'. Code: {response.status_code}, Text: {response.text}.")

# --------------------------------------------
# --------------------------------------------
# ----------------- Products -----------------
# --------------------------------------------
# --------------------------------------------

@pytest.fixture
def spawn_products(data, api_client, cleanup_products):
    """
    Factory fixture for creating products via API.
    """
    def _spawn(amount: int = 1):
        products = []
        for _ in range(amount):
            payload = {"name": f"test_{data.random_word('capitalize', 4)}", 
                       "type": "simple", 
                       "regular_price": data.random_price()
                       }
            response = api_client.create_product(payload)
            assert response.status_code in (200, 201), f"Product creation failed! Response status code: {response.status_code}."
            product = response.json()
            products.append(product)
            cleanup_products.append(product["id"])
        return products
    return _spawn

@pytest.fixture
def cleanup_products(api_client):
    """
    Fixture for deleting a product via API after tests.
    """
    product_ids = []
    yield product_ids
    for p_id in product_ids:
        response = api_client.delete_product(p_id)
        if response.status_code not in (200, 404, 410):
            print(f"Failed to delete product with id '{p_id}'. Code: {response.status_code}, Text: {response.text}.")