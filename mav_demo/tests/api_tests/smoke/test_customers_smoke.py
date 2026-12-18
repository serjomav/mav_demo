import pytest
import allure

@pytest.mark.smoke
@pytest.mark.api
@pytest.mark.customers
class TestCustomersSmoke:

    """
    Smoke tests for the 'customers' endpoint.
    """

    allure.title("GET all customers")
    def test_get_customers_returns_200_and_list(self, api_client):
        """
        Asserts that response is 200 OK and that
        the response body was a list (multiple customers).
        """

        response = api_client.read_customer()
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert isinstance(response.json(), list), f"The response body does not contain a list."

    allure.title("GET single customer")
    def test_get_one_customer_returns_200(self,spawn_customers, api_client):
        """
        Asserts that response is 200 OK and that
        The response body has the correct customer (by id).
        """

        spawn_customers(1)
        customers = api_client.read_customer().json()
        assert len(customers) > 0, "No customers exist."
        customer_id = customers[0]["id"]
        response = api_client.read_customer(customer_id)
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert response.json()["id"] == customer_id, f"The id of the customer is {response.json()['id']}."

    allure.title("POST and DELETE a customer")
    def test_create_and_delete_customer(self, api_client, data, cleanup_customers):
        """
        Assert that created customer response code is 200 OK,
        that the response body contains correct values
        and that, when deleted, status code is also 200 OK.
        """

        payload = {"email" : data.random_email(),
                   "first_name" : data.random_word("capitalize", 5),
                   "last_name" : data.random_word("capitalize", 8),
                   "password" : data.random_pass("mashup", 6)
                   }
        created = api_client.create_customer(payload)
        assert created.status_code in (200, 201), f"The response status code is {created.status_code}"
        created_json = created.json()
        customer_id = created_json["id"]
        cleanup_customers.append(customer_id)
        assert created_json["email"] == payload["email"], f"Wrong email! Got {created_json['email']}"
        assert created_json["first_name"] == payload["first_name"], f"Wrong first name! Got {created_json['first_name']}"
        assert created_json["last_name"] == payload["last_name"], f"Wrong last name! Got {created_json['last_name']}"
        deleted = api_client.delete_customer(customer_id)
        assert deleted.status_code == 200, f"The response status code is {deleted.status_code}."