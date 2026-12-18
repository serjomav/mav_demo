import pytest
import allure


@pytest.mark.regression
@pytest.mark.api
@pytest.mark.customers
class TestCustomersRegression:
    """
    Regression tests for customers endpoint.
    Positive and Negative test cases.
    """

# --------------------------------------------------
# --------------------------------------------------
# ----------------- Positive tests -----------------
# --------------------------------------------------
# --------------------------------------------------

    @allure.title("POST a customer with valid JSON body")
    def test_create_valid_customer(self, data, api_client, cleanup_customers):
        """
        Creates the customer, asserts that the response code is 200 or 201
        and that the response body contains correct data.
        After all asserts - cleans up the created customer.
        """
        payload = {"email" : data.random_email(),
                   "first_name" : data.random_word("capitalize", 5),
                   "last_name" : data.random_word("capitalize", 8),
                   "password" : data.random_pass("mashup", 8)
                   }
        response = api_client.create_customer(payload)
        assert response.status_code in (200, 201), \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        cleanup_customers.append(response_json["id"])
        assert response_json["email"] == payload["email"], \
            f"Response body 'email' is not as expected! Got: {response_json['email']}"
        assert response_json["first_name"] == payload["first_name"], \
            f"Response body 'first_name' is not as expected! Got: {response_json['first_name']}"
        assert response_json["last_name"] == payload["last_name"], \
            f"Response body 'last_name' is not as expected! Got: {response_json['last_name']}"
        read_customer = api_client.read_customer(response_json["id"])
        assert read_customer.status_code == 200, \
            f"Response status code is {read_customer.status_code}!"

    @allure.title("GET a single valid customer")
    def test_read_valid_customer(self, spawn_customers, api_client):
        """
        Creates a single customer with fixture,
        reads that customer and asserts that the response code is 200.
        """
        customer_id = spawn_customers(1)[0]["id"]
        response = api_client.read_customer(customer_id)
        assert response.status_code == 200, \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        assert response_json["id"] == customer_id, \
            f"Response body 'id' is not as expected! Got: {response_json['id']}"

    @allure.title("GET all valid customers")
    def test_read_valid_customers(self, api_client):
        """
        Asserts that the response code is 200
        and that the response is a list (even if an empty one).
        """
        response = api_client.read_customer()
        assert response.status_code == 200, \
            f"Response status code is {response.status_code}!"
        assert isinstance(response.json(), list)
 
    @allure.title("PUT a valid customer with valid JSON body")   
    def test_update_valid_customer(self, spawn_customers, data, api_client):
        """
        Creates a single customer with fixture,
        updates that customer and asserts that the response code is 200
        or 201 and that the response body contains correct data. 
        """
        customer_id = spawn_customers(1)[0]["id"]
        payload = {"email": data.random_email("update_test_", length=5)}
        response = api_client.update_customer(customer_id, payload)
        assert response.status_code in (200, 201), \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        assert response_json["email"] == payload["email"], \
            f"Response body 'email' is not as expected! Got: {response_json['email']}"

    @allure.title("DELETE a valid customer")
    def test_delete_valid_customer(self, spawn_customers, api_client):
        """
        Creates a single customer with fixture,
        deletes that customer and asserts that the response
        code is 200, 404 or 410.
        """
        customer_id = spawn_customers(1)[0]["id"]
        response = api_client.delete_customer(customer_id)
        assert response.status_code in (200, 404, 410), \
            f"Response status code is {response.status_code}!"
        read_customer = api_client.read_customer(customer_id)
        assert read_customer.status_code == 404, \
            f"Response status code is {read_customer.status_code}!"

# --------------------------------------------------
# --------------------------------------------------
# ----------------- Negative tests -----------------
# --------------------------------------------------
# --------------------------------------------------

    @allure.title("POST a customer with invalid JSON body")
    @pytest.mark.parametrize("payload", [
        pytest.param({}, id="empty_payload"),
        pytest.param({"email" : "validtestemail@mav.mav"}, id="only_email"),
        pytest.param({"password" : "VaLiD!pAsS!123"}, id="only_password"),
        pytest.param({"email" : "invalidemail", "password" : "VaLiD!pAsS!123"}, id="invalid_email"),
        pytest.param({"email" : "validtestemail@mav.mav", "password" : "V"}, id="invalid_pass", 
                     marks=pytest.mark.skip(reason="Woocommerce allows password to be 1 symbol.")),
        pytest.param({"email" : "validtestemail@mav.mav", "password" : "VaLiD!pAsS!123", "nonexistent_key" : "nonexistent_value"}, id="nonexistent_key", 
                     marks=pytest.mark.skip(reason="Woocommerce allows this.")),
        pytest.param({"email" : "validtestemail@mav.mav", "password" : "VaLiD!pAsS!123", "first_name": "1234"}, id="invalid_first_name", 
                     marks=pytest.mark.skip(reason="Woocommerce allows numbers in first name / last name.")),
    ])
    def test_create_customer_with_invalid_payload(self, api_client, payload, cleanup_customers):
        """
        Asserts that the response code is 400
        when payload is invalid.
        All invalid payloads are held in parametrize fixture.
        """
        response = api_client.create_customer(payload)
        if response.status_code in (200, 201):
            cleanup_customers.append(response.json()["id"])
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Payload: {payload}."

    @allure.title("POST a customer with an email that is already taken")
    def test_create_customer_with_taken_email(self, api_client, spawn_customers, cleanup_customers):
        """
        Creates a single customer with fixture
        and asserts that attempting to create
        a customer with the same email results
        in status code 400
        """
        customer_email = spawn_customers(1)[0]["email"]
        payload = {"email" : customer_email,
                   "password" : "VaLiD!pAsS!123"}
        response = api_client.create_customer(payload)
        if response.status_code in (200, 201):
            cleanup_customers.append(response.json()["id"])
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}!"

    @allure.title("GET an invalid customer")     
    @pytest.mark.parametrize("customer_id", [
        pytest.param(999999, id="large_id"),
        pytest.param(0, id="zero_id"),
        pytest.param(-1, id="negative_id")
    ])
    def test_read_nonexistent_customer(self, api_client, customer_id):
        """
        Asserts that the response code is 404
        when reading a nonexistent customer.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.read_customer(customer_id)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}! customer id: {customer_id}."

    @allure.title("PUT an invalid customer")
    @pytest.mark.parametrize("customer_id, payload", [
        pytest.param(999999, {}, id="large_id"),
        pytest.param(0, {}, id="zero_id"),
        pytest.param(-1, {}, id="negative_id")
])
    def test_update_nonexistent_customer(self, customer_id, payload, api_client):
        """
        Asserts that the response code is 404
        when updating a nonexistent customer.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.update_customer(customer_id, payload)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}! customer id: {customer_id}"

    @allure.title("PUT a valid customer with invalid JSON body")
    @pytest.mark.parametrize("payload", [
        pytest.param({"email" :  ""}, id="invalid_email"),
        pytest.param({"password" :  ""}, id="invalid_password", marks=pytest.mark.skip(reason="Woocommerce allows this.")),
        pytest.param({"nonexistent_key" : "nonexistent_value"}, id="nonexistent_key", marks=pytest.mark.skip(reason="Woocommerce allows this."))
    ])
    def test_update_customer_with_invalid_value(self, payload, spawn_customers, api_client):
        """
        Asserts that the response code is 400
        when updating a customer with an invalid value.
        All invalid payloads are held in parametrize fixture.
        """
        customer_id = spawn_customers(1)[0]["id"]
        response = api_client.update_customer(customer_id, payload)
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Payload: {payload}."


    @allure.title("PUT a valid customer with an email that is already taken")
    def test_update_customer_with_taken_email(self, spawn_customers, api_client):
        """
        Creates two customers with fixture
        and asserts that attempting to update
        a customer with the same email results
        in status code 400
        """
        customers = spawn_customers(2)
        customer_id = customers[1]["id"]
        customer_email = customers[0]["email"]
        payload = {"email" : customer_email}
        response = api_client.update_customer(customer_id, payload)
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}!"

    @allure.title("DELETE an invalid customer")
    @pytest.mark.parametrize("customer_id", [
        pytest.param(999999, id="large_id"),
        pytest.param(0, id="zero_id"),
        pytest.param(-1, id="negative_id")
    ])
    def test_delete_nonexistent_customer(self, customer_id, api_client):
        """
        Asserts that the response code is 404
        when deleting a nonexistent customer.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.delete_customer(customer_id)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}!"