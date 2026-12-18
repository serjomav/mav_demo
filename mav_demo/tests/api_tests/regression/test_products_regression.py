import pytest
import allure


@pytest.mark.regression
@pytest.mark.api
@pytest.mark.products
class TestProductsRegression:
    """
    Regression tests for products endpoint.
    Positive and Negative test cases.
    """

# --------------------------------------------------
# --------------------------------------------------
# ----------------- Positive tests -----------------
# --------------------------------------------------
# --------------------------------------------------

    @allure.title("POST a product with valid JSON body")
    def test_create_valid_product(self, data, api_client, cleanup_products):
        """
        Creates the product, asserts that the response code is 200 or 201
        and that the response body contains correct data.
        After all asserts - cleans up the created product.
        """
        payload = {"name": f"test_{data.random_word('capitalize')}", 
                   "type": "simple", 
                   "regular_price": data.random_price()
                   }
        response = api_client.create_product(payload)
        assert response.status_code in (200, 201), \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        cleanup_products.append(response_json["id"])
        assert response_json["name"] == payload["name"], \
            f"Response body 'name' is not as expected! Got: {response_json['name']}"
        assert response_json["type"] == payload["type"], \
            f"Response body 'type' is not as expected! Got: {response_json['type']}"
        assert response_json["regular_price"] == payload["regular_price"], \
            f"Response body 'regular_price' is not as expected! Got: {response_json['regular_price']}"
        read_product = api_client.read_product(response_json["id"])
        assert read_product.status_code == 200, \
            f"Response status code is {read_product.status_code}!"

    @allure.title("GET a single valid product")
    def test_read_valid_product(self, spawn_products, api_client):
        """
        Creates a single product with fixture,
        reads that product and asserts that the response code is 200.
        """
        product_id = spawn_products(1)[0]["id"]
        response = api_client.read_product(product_id)
        assert response.status_code == 200, \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        assert response_json["id"] == product_id, \
            f"Response body 'id' is not as expected! Got: {response_json['id']}"


    @allure.title("GET all valid products")
    def test_read_valid_products(self, api_client):
        """
        Asserts that the response code is 200
        and that the response is a list (even if an empty one).
        """
        response = api_client.read_product()
        assert response.status_code == 200, \
            f"Response status code is {response.status_code}!"
        assert isinstance(response.json(), list)

    @allure.title("PUT a valid product with valid JSON body")
    def test_update_valid_product(self, spawn_products, data, api_client):
        """
        Creates a single product with fixture,
        updates that product and asserts that the response code is 200
        or 201 and that the response body contains correct data. 
        """
        product_id = spawn_products(1)[0]["id"]
        payload = {"name" : f"update_{data.random_word('lowercase', 5)}",
                   "regular_price": data.random_price()}
        response = api_client.update_product(product_id, payload)
        assert response.status_code in (200, 201), \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        assert response_json["name"] == payload["name"], \
            f"Response body 'name' is not as expected! Got: {response_json['name']}"
        assert response_json["regular_price"] == payload["regular_price"], \
            f"Response body 'regular_price' is not as expected! Got: {response_json['regular_price']}"

    @allure.title("DELETE a valid product")
    def test_delete_valid_product(self, spawn_products, api_client):
        """
        Creates a single product with fixture,
        deletes that product and asserts that the response
        code is 200, 404 or 410.
        """
        product_id = spawn_products(1)[0]["id"]
        response = api_client.delete_product(product_id)
        assert response.status_code in (200, 404, 410), \
            f"Response status code is {response.status_code}!"
        read_product = api_client.read_product(product_id)
        assert read_product.status_code == 404, \
            f"Response status code is {read_product.status_code}!"

# --------------------------------------------------
# --------------------------------------------------
# ----------------- Negative tests -----------------
# --------------------------------------------------
# --------------------------------------------------

    @allure.title("POST a product with invalid JSON body")
    @pytest.mark.parametrize("payload", [
        pytest.param({}, id="empty_payload", 
                     marks=pytest.mark.skip(reason="Woocommerce allows this, it places base values in the required fields.")),
        pytest.param({"name" : "valid_name", "type" : "nonexistent", "regular_price" : "1000"}, id="invalid_type"),
        pytest.param({"name" : "valid_name", "status" : "nonexistent", "regular_price" : "1000"}, id="invalid_status"),
        pytest.param({"name" : "valid_name", "type" : "simple", "status" : "published", "regular_price" : "-1000"}, id="negative_price", 
                     marks=pytest.mark.skip(reason="Woocommerce allows this, leaves price empty.")),
    ])
    def test_create_product_with_invalid_payload(self, api_client, payload, cleanup_products):
        """
        Asserts that the response code is 400
        when payload is invalid.
        All invalid payloads are held in parametrize fixture.
        """
        response = api_client.create_product(payload)
        if response.status_code in (200, 201):
            cleanup_products.append(response.json()["id"])
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Payload: {payload}."

    @allure.title("POST a product with slug that is already taken")
    @pytest.mark.skip(reason="Woocommerce allows this, adds n+1 to every repeating slug, e.g. name, name-2, name-3...")
    def test_create_product_with_taken_slug(self, api_client, spawn_products, cleanup_products):
        """
        Creates a single product with fixture
        and asserts that attempting to create
        a product with the same email results
        in status code 400
        """
        slug = spawn_products(1)[0]["slug"]
        payload = {"name" : "valid_name",
                   "slug" : slug}
        response = api_client.create_product(payload)
        if response.status_code in (200, 201):
            cleanup_products.append(response.json()["id"])
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}!"

    @allure.title("GET an invalid product") 
    @pytest.mark.parametrize("product_id", [
        pytest.param(999999, id="large_id"),
        pytest.param(0, id="zero_id"),
        pytest.param(-1, id="negative_id")
    ])
    def test_read_nonexistent_product(self, api_client, product_id):
        """
        Asserts that the response code is 404
        when reading a nonexistent product.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.read_product(product_id)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}! product id: {product_id}."

    @allure.title("PUT an invalid product with valid JSON body")
    @pytest.mark.parametrize("product_id, payload", [
        pytest.param(999999, {}, id="large_id"),
        pytest.param(0, {}, id="zero_id"),
        pytest.param(-1, {}, id="negative_id", 
                     marks=pytest.mark.skip(reason="Woocommerce returns 404 for negative id."))
])
    def test_update_nonexistent_product(self, product_id, payload, api_client):
        """
        Asserts that the response code is 400
        when updating a nonexistent product.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.update_product(product_id, payload)
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! product id: {product_id}"

    @allure.title("PUT a valid produc with invalid JSON body")
    @pytest.mark.parametrize("payload", [
        pytest.param({"type" :  "oogabooga"}, id="invalid_type"),
        pytest.param({"status" :  "oogabooga"}, id="invalid_status"),

    ])
    def test_update_product_with_invalid_value(self, payload, spawn_products, api_client):
        """
        Asserts that the response code is 400
        when updating a product with an invalid value.
        All invalid payloads are held in parametrize fixture.
        """
        product_id = spawn_products(1)[0]["id"]
        response = api_client.update_product(product_id, payload)
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Payload: {payload}."

    @allure.title("DELETE an invalid product")
    @pytest.mark.parametrize("product_id", [
        pytest.param(999999, id="large_id"),
        pytest.param(0, id="zero_id"),
        pytest.param(-1, id="negative_id")
    ])
    def test_delete_nonexistent_product(self, product_id, api_client):
        """
        Asserts that the response code is 404
        when deleting a nonexistent product.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.delete_product(product_id)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}!"