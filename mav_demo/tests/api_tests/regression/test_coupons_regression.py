import pytest
import allure


@pytest.mark.regression
@pytest.mark.api
@pytest.mark.coupons
class TestCouponsRegression:
    """
    Regression tests for coupons endpoint.
    Positive and Negative test cases.
    """

# --------------------------------------------------
# --------------------------------------------------
# ----------------- Positive tests -----------------
# --------------------------------------------------
# --------------------------------------------------

    @allure.title("POST a coupon with valid JSON body")
    def test_create_valid_coupon(self, data, api_client, cleanup_coupons):
        """
        Creates the coupon, asserts that the response code is 200 or 201
        and that the response body contains correct data.
        After all asserts - cleans up the created coupon.
        """
        payload = {"code": f"test_{data.random_word('lowercase', 4)}",
                   "amount" : data.random_percent(),
                   "discount_type" : "percent",
                   "description": f"Test description: {data.random_word('capitalize')} {data.random_word('lowercase')}"
                   }
        response = api_client.create_coupon(payload)
        assert response.status_code in (200, 201), \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        cleanup_coupons.append(response_json["id"])
        assert response_json["code"] == payload["code"], \
            f"Response body 'code' is not as expected! Got: {response_json['code']}"
        assert response_json["amount"] == payload["amount"], \
            f"Response body 'amount' is not as expected! Got: {response_json['amount']}"
        assert response_json["discount_type"] == payload["discount_type"], \
            f"Response body 'discount_type' is not as expected! Got: {response_json['discount_type']}"
        assert response_json["description"] == payload["description"], \
            f"Response body 'description is not as expected! Got: {response_json['description']}"
        read_coupon = api_client.read_coupon(response_json["id"])
        assert read_coupon.status_code == 200, \
            f"Response status code is {read_coupon.status_code}!"

    @allure.title("GET a single valid coupon")
    def test_read_valid_coupon(self, spawn_coupons, api_client):
        """
        Creates a single coupon with fixture,
        reads that coupon and asserts that the response code is 200.
        """
        coupon_id = spawn_coupons(1)[0]["id"]
        response = api_client.read_coupon(coupon_id)
        assert response.status_code == 200, \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        assert response_json["id"] == coupon_id, \
            f"Response body 'id' is not as expected! Got: {response_json['id']}"

    @allure.title("GET all valid coupons")
    def test_read_valid_coupons(self, api_client):
        """
        Asserts that the response code is 200
        and that the response is a list (even if an empty one).
        """
        response = api_client.read_coupon()
        assert response.status_code == 200, \
            f"Response status code is {response.status_code}!"
        assert isinstance(response.json(), list)

    @allure.title("PUT a valid coupon with a valid JSON body")
    def test_update_valid_coupon(self, spawn_coupons, data, api_client):
        """
        Creates a single coupon with fixture,
        updates that coupon and asserts that the response code is 200
        or 201 and that the response body contains correct data. 
        """
        coupon_id = spawn_coupons(1)[0]["id"]
        payload = {"code": f"new_code_{data.random_word('lowercase', 3)}"}
        response = api_client.update_coupon(coupon_id, payload)
        assert response.status_code in (200, 201), \
            f"Response status code is {response.status_code}!"
        response_json = response.json()
        assert response_json["code"] == payload["code"], \
            f"Response body 'code' is not as expected! Got: {response_json['code']}"

    @allure.title("DELETE a valid coupon")
    def test_delete_valid_coupon(self, spawn_coupons, api_client):
        """
        Creates a single coupon with fixture,
        deletes that coupon and asserts that the response
        code is 200, 404 or 410.
        """
        coupon_id = spawn_coupons(1)[0]["id"]
        response = api_client.delete_coupon(coupon_id)
        assert response.status_code in (200, 404, 410), \
            f"Response status code is {response.status_code}!"
        read_coupon = api_client.read_coupon(coupon_id)
        assert read_coupon.status_code == 404, \
            f"Response status code is {read_coupon.status_code}!"

# --------------------------------------------------
# --------------------------------------------------
# ----------------- Negative tests -----------------
# --------------------------------------------------
# --------------------------------------------------
    
    @allure.title("POST a coupon with invalid JSON body")
    @pytest.mark.parametrize("payload", [
        pytest.param({}, id="empty_payload"),
        pytest.param({"code" :  ""}, id="invalid_required_key_value"),
        pytest.param({"code" : "test_nonex", "nonexistent_key" : "nonexistent_value"}, id="nonexistent_key", 
                     marks=pytest.mark.skip(reason="Woocommerce allows this.")),
        pytest.param({"amount" : "67.69"}, id="missing_required_key"),
        pytest.param({"code" : "over100", "amount" : "200.00", "discount_type": "percent"}, id="amount_over_100"),
        pytest.param({"code" : "under0", "amount" : "-0.01"}, id="amount_under_0"),
        pytest.param({"code" : "test", "discount_type" : "invalid"}, id="invalid_discount_type")
    ])
    def test_create_coupon_with_invalid_payload(self, api_client, payload, cleanup_coupons):
        """
        Asserts that the response code is 400
        when payload is invalid.
        All invalid payloads are held in parametrize fixture.
        """
        response = api_client.create_coupon(payload)
        if response.status_code in (200, 201):
            cleanup_coupons.append(response.json()["id"])
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Payload: {payload}."

    @allure.title("GET an invalid coupon")
    @pytest.mark.parametrize("coupon_id", [
        pytest.param(999999, id="large_id"),
        pytest.param(0, id="zero_id"),
        pytest.param(-1, id="negative_id")
    ])
    def test_read_nonexistent_coupon(self, api_client, coupon_id):
        """
        Asserts that the response code is 404
        when reading a nonexistent coupon.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.read_coupon(coupon_id)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}! Coupon id: {coupon_id}."

    @allure.title("PUT an invalid coupon")
    @pytest.mark.parametrize("coupon_id, payload", [
        pytest.param(999999, {}, id="large_id"),
        pytest.param(0, {}, id="zero_id"),
        pytest.param(-1, {}, id="negative_id", 
                     marks=pytest.mark.skip(reason="Woocommerce returns 404, waiting for change to unskip"))
])
    def test_update_nonexistent_coupon(self, coupon_id, payload, api_client):
        """
        Asserts that the response code is 400
        when updating a nonexistent coupon.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.update_coupon(coupon_id, payload)
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Coupon id: {coupon_id}"

    @allure.title("PUT a coupon with invalid JSON body")
    @pytest.mark.parametrize("payload", [
        pytest.param({"code" :  ""}, id="invalid_required_key_value", 
                     marks=pytest.mark.skip(reason="Woocommerce allows this.")),
        pytest.param({"nonexistent_key" : "nonexistent_value"}, id="nonexistent_key", 
                     marks=pytest.mark.skip(reason="Woocommerce allows this.")),
        pytest.param({"amount" : "200.00"}, id="amount_over_100"),
        pytest.param({"amount" : "-0.01"}, id="amount_under_0"),
        pytest.param({"discount_type" : "invalid"}, id="invalid_discount_type")
    ])
    def test_update_coupon_with_invalid_value(self, payload, spawn_coupons, api_client):
        """
        Asserts that the response code is 400
        when updating a coupon with an invalid value.
        All invalid payloads are held in parametrize fixture.
        """
        coupon_id = spawn_coupons(1)[0]["id"]
        response = api_client.update_coupon(coupon_id, payload)
        assert response.status_code == 400, \
            f"Response status code is {response.status_code}! Payload: {payload}."

    @allure.title("DELETE an invalid coupon")
    @pytest.mark.parametrize("coupon_id", [
        pytest.param(999999, id="large_id"),
        pytest.param(0, id="zero_id"),
        pytest.param(-1, id="negative_id")
    ])
    def test_delete_nonexistent_coupon(self, coupon_id, api_client):
        """
        Asserts that the response code is 404
        when deleting a nonexistent coupon.
        All invalid ids are held in parametrize fixture.
        """
        response = api_client.delete_coupon(coupon_id)
        assert response.status_code == 404, \
            f"Response status code is {response.status_code}!"