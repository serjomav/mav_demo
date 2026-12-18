import pytest
import allure

@pytest.mark.smoke
@pytest.mark.api
@pytest.mark.products
class TestProductsSmoke:
    
    """
    Smoke tests for the 'products' endpoint.
    """
    allure.title("GET all products")
    def test_get_product_returns_200_and_list(self, api_client):
        """
        Asserts that response is 200 OK and that
        the response body was a list (multiple products).
        """

        response = api_client.read_product()
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert isinstance(response.json(), list), f"The response body does not contain a list."

    allure.title("GET single product")
    def test_get_one_product_returns_200(self, spawn_products, api_client):
        """
        Asserts that response is 200 OK and that
        the response body has the correct product (by id).
        """

        spawn_products(1)
        products = api_client.read_product().json()
        assert len(products) > 0, "No products exist"
        product_id = products[0]["id"]
        response = api_client.read_product(product_id)
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert response.json()["id"] == product_id, f"The id of the product is {response.json()['id']}."

    allure.title("POST and DELETE a product")
    def test_create_and_delete_product(self, api_client, data, cleanup_products):
        """
        Assert that created product response code is 200 OK
        that the response body contains correct values
        and that, when deleted, status code is also 200 OK.
        """

        payload = {"name": data.random_word("capitalize"), 
                   "type": "simple", 
                   "regular_price": "3500.00"
                   }
        created = api_client.create_product(payload)
        assert created.status_code in (200, 201), f"The response status code is {created.status_code}"
        created_json = created.json()
        product_id = created_json["id"]
        cleanup_products.append(product_id)
        assert created_json["name"] == payload["name"], f"Wrong name! Got {created_json['name']}"
        assert created_json["regular_price"] == payload["regular_price"], f"Wrong price! Got {created_json['regular_price']}"
        deleted = api_client.delete_product(product_id)
        assert deleted.status_code == 200, f"The response status code is {deleted.status_code}."