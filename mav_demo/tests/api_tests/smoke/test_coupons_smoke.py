import pytest
import allure

@pytest.mark.smoke
@pytest.mark.api
@pytest.mark.coupons
class TestCouponsSmoke:

    """
    Smoke tests for the 'coupons' endpoint.
    """
    
    allure.title("GET all coupons")
    def test_get_coupons_returns_200_and_list(self, api_client):
        """
        Asserts that response is 200 OK and that
        the response body was a list (multiple coupons).
        """

        response = api_client.read_coupon()
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert isinstance(response.json(), list), f"The response body does not contain a list."

    allure.title("GET single coupon")
    def test_get_one_coupon_returns_200(self, spawn_coupons, api_client):
        """
        Asserts that response is 200 OK and that
        the response body has the correct coupon (by id).
        """
        
        spawn_coupons(1)
        coupons = api_client.read_coupon().json()
        assert len(coupons) > 0, "No coupons exist."
        coupon_id = coupons[0]["id"]
        response = api_client.read_coupon(coupon_id)
        assert response.status_code == 200, f"The response status code is {response.status_code}."
        assert response.json()["id"] == coupon_id, f"The id of the coupon is {response.json()['id']}."

    allure.title("POST and DELETE a coupon")
    def test_create_and_delete_coupon(self, api_client, data, cleanup_coupons):
        """
        Assert that created coupon response code is 200 OK,
        that the response body contains correct values
        and that, when deleted, status code is also 200 OK.
        """

        payload = {
            "code" : "test_" + data.random_word("lowercase", 5),
            "amount" : "100.00",
            "discount_type" : "percent"
            }
        created = api_client.create_coupon(payload)
        assert created.status_code in (200, 201), f"The response status code is {created.status_code}"
        created_json = created.json()
        coupon_id = created_json["id"]
        cleanup_coupons.append(coupon_id)
        assert created_json["code"] == payload["code"], f"Wrong code! Got {created_json['code']}"
        assert created_json["amount"] == payload["amount"], f"Wrong amount! Got {created_json['amount']}"
        assert created_json["discount_type"] == payload["discount_type"], f"Wrong discount type! Got {created_json['discount_type']}"
        deleted = api_client.delete_coupon(coupon_id)
        assert deleted.status_code == 200, f"The response status code is {deleted.status_code}."