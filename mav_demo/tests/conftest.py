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

# -----------------------------------------------------
# ----------------- Working with Data -----------------
# -----------------------------------------------------

@pytest.fixture()
def data():
    """
    Fixture for generating random data.
    """
    return DataGenerators()

@pytest.fixture()
def config():
    """
    Fixture with general configuration.
    """
    return GeneralConfig()

@pytest.fixture()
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
# ----------------- API section -----------------
# -----------------------------------------------

@pytest.fixture()
def api_client():
    """
    Fixture for API client with basic API methods for main endpoints.
    """
    return WooCommerceClient()

# -------------------------------------------
# ----------------- Coupons -----------------
# -------------------------------------------

@pytest.fixture()
def spawn_coupons(api_client):
    """
    Fixture for creating a coupon via API for tests.
    """
    pass

@pytest.fixture()
def cleanup_coupon(api_client):
    """
    Fixture for deleting a coupon via API after tests.
    """
    coupons_ids = []
    yield coupons_ids
    for c_id in coupons_ids:
        response = api_client.delete_coupon(c_id)
        if response not in (200, 404, 410):
            print(f"Failed to delete coupon with id 'c_id'. Code: {response.status_code}, Text: {response.text}.")

# ---------------------------------------------
# ----------------- Customers -----------------
# ---------------------------------------------

@pytest.fixture()
def spawn_customer(api_client):
    """
    Fixture for creating a customer via API for tests.
    """
    pass

@pytest.fixture()
def cleanup_customers(api_client):
    """
    Fixture for deleting a customer via API after tests.
    """
    customers_ids = []
    yield customers_ids
    for c_id in customers_ids:
        response = api_client.delete_customer(c_id)
        if response.status_code not in (200, 404, 410):
            print(f"Failed to delete customer with id 'c_id'. Code: {response.status_code}, Text: {response.text}.")

# ------------------------------------------
# ----------------- Orders -----------------
# ------------------------------------------

@pytest.fixture()
def spawn_order(api_client):
    """
    Fixture for creating an order via API for tests.
    """
    pass

@pytest.fixture()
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
# ----------------- Products -----------------
# --------------------------------------------

@pytest.fixture()
def spawn_product(api_client):
    """
    Fixture for creating a product via API for tests.
    """
    pass

@pytest.fixture()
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