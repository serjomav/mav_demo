import os
import requests
from requests_oauthlib import OAuth1
from mav_demo.helpers.config_helpers import get_base_url

class WooCommerceClient:
    """
    Inside this class are HTTP CRUD methods.
    All are dependent on the _request method as a base.
    Methods are devided by endpoints.
    """
    def __init__(self):
        self.base_url = get_base_url() + "/wp-json/wc/v3"
        self.auth = OAuth1(
        os.environ["CONSUMER_KEY"],
        os.environ["CONSUMER_SECRET"],
        signature_method="HMAC-SHA1",
        )
        self.session = requests.Session()
        self.session.auth = self.auth

    def _request(self, method, endpoint, **kwargs):
        """
        Universal request method. Builds the URL from base_url + endpoint,
        sends the request with session-scoped OAuth1 auth, returns Response.
        """

        url = f"{self.base_url}/{endpoint}"
        response = self.session.request(method, url, **kwargs)
        return response

# -------------------------------------------
# -------------------------------------------
# ----------------- Coupons -----------------
# -------------------------------------------
# -------------------------------------------

    def create_coupon(self, payload):
        return self._request("POST", "coupons", json=payload)

    def read_coupon(self, coupon_id=None):
        if coupon_id is None:
            return self._request("GET", "coupons")
        else:
            return self._request("GET", f"coupons/{coupon_id}")

    def update_coupon(self, coupon_id, payload):
        return self._request("PUT", f"coupons/{coupon_id}", json=payload)

    def delete_coupon(self, coupon_id, force=True):
        return self._request("DELETE", f"coupons/{coupon_id}", params={"force": force})

# ---------------------------------------------
# ---------------------------------------------
# ----------------- Customers -----------------
# ---------------------------------------------
# ---------------------------------------------

    def create_customer(self, payload):
        return self._request("POST", "customers", json=payload)

    def read_customer(self, customer_id=None):
        if customer_id is None:
            return self._request("GET", "customers")
        else:
            return self._request("GET", f"customers/{customer_id}")

    def update_customer(self, customer_id, payload):
        return self._request("PUT", f"customers/{customer_id}", json=payload)

    def delete_customer(self, customer_id, force=True):
        return self._request("DELETE", f"customers/{customer_id}", params={"force": force})

# ------------------------------------------
# ------------------------------------------
# ----------------- Orders -----------------
# ------------------------------------------
# ------------------------------------------

    def create_order(self, payload):
        return self._request("POST", "orders", json=payload)
    
    def read_order(self, order_id=None):
        if order_id is None:
            return self._request("GET", "orders")
        else:
            return self._request("GET", f"orders/{order_id}")

    def update_order(self, order_id, payload):
        return self._request("PUT", f"orders/{order_id}", json=payload)

    def delete_order(self, order_id, force=True):
        return self._request("DELETE", f"orders/{order_id}", params={"force": force})

# --------------------------------------------
# --------------------------------------------
# ----------------- Products -----------------
# --------------------------------------------
# --------------------------------------------

    def create_product(self, payload):
        return self._request("POST", "products", json=payload)

    def read_product(self, product_id=None):
        if product_id is None:
            return self._request("GET", "products")
        else:
            return self._request("GET", f"products/{product_id}")

    def update_product(self, product_id, payload):
        return self._request("PUT", f"products/{product_id}", json=payload)

    def delete_product(self, product_id, force=True):
        return self._request("DELETE", f"products/{product_id}", params={"force": force})