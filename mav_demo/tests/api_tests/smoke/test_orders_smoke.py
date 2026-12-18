import pytest
import allure

@pytest.mark.smoke
@pytest.mark.api
@pytest.mark.orders
class TestOrdersSmoke:

    """
    Smoke tests for the 'orders' endpoint.
    """
    allure.title("GET all orders")
    def test_get_orders_returns_200_and_list(self, api_client):
        """
        Asserts that response is 200 OK and that
        the response body was a list (multiple orders).
        """

        response = api_client.read_order()
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert isinstance(response.json(), list), f"The response body does not contain a list."

    allure.title("GET single order")
    def test_get_one_order_returns_200(self, spawn_orders, api_client):
        """
        Asserts that response is 200 OK and that
        the response body has the correct order (by id).
        """

        spawn_orders(1)
        orders = api_client.read_order().json()
        assert len(orders) > 0, "No orders exist"
        order_id = orders[0]["id"]
        response = api_client.read_order(order_id)
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert response.json()["id"] == order_id, f"The id of the product is {response.json()['id']}."

    allure.title("POST and DELETE an order")
    def test_create_and_delete_order(self, spawn_products, api_client, data, cleanup_orders):
        """
        Assert that created order response code is 200 OK,
        that the response body contains correct values
        and that, when deleted, status code is also 200 OK.
        """
        
        product = spawn_products(1)[0]
        payload = {"payment_method": "bacs",
                   "billing": {
                               "first_name": "Test",
                               "last_name": "User",
                               "email": data.random_email(length=3)
                                },
                   "line_items": [{"product_id": product["id"], "quantity": 3}]
                   }
        created = api_client.create_order(payload)
        assert created.status_code in (200, 201), f"The response status code is {created.status_code}"
        created_json = created.json()
        order_id = created_json["id"]
        cleanup_orders.append(order_id)
        assert created_json["billing"]["first_name"] == payload["billing"]["first_name"], f"Wrong name! Got {created_json['billing']['first_name']}"
        assert created_json["billing"]["last_name"] == payload["billing"]["last_name"], f"Wrong last name! Got {created_json['billing']['last_name']}"
        assert created_json["billing"]["email"] == payload["billing"]["email"], f"Wrong email! Got {created_json['billing']['email']}"
        assert len(created_json["line_items"]) == 1, f"Expected 1 line_items, got {len(created_json['line_items'])}"
        assert created_json["line_items"][0]["product_id"] == product["id"], f"Wrong product_id! Got {created_json['line_items'][0]['product_id']}"
        assert created_json["line_items"][0]["quantity"] == 3, f"Wrong quantity! Got {created_json['line_items'][0]['quantity']}"
        deleted = api_client.delete_order(order_id)
        assert deleted.status_code == 200, f"The response status code is {deleted.status_code}."