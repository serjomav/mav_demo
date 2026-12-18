import pytest
import allure
from mav_demo.ui.Pages_and_Locators.Pages.MyAccount import MyAccountOut
from mav_demo.ui.Pages_and_Locators.Pages.MyAccount import MyAccountIn


@pytest.mark.usefixtures('driver')
@pytest.mark.regression
@pytest.mark.ui
class TestPositiveLoginUser:

    """
    Regression test suite for the login feature.
    Positive tests.
    """

    allure.title("Login as a valid customer")
    def test_login_valid_user(self, spawn_customers):
        """
        Tests log in with valid credentials taken from .env
        """
        customer = spawn_customers(1)[0]
        username = customer["username"]
        password = customer["_password"]

        my_account_out = MyAccountOut(self.driver)
        my_account_in = MyAccountIn(self.driver)

        with allure.step("Go to My Account page"):
            my_account_out.go_to_my_account()

        with allure.step("Input valid credentials and click log in"):
            my_account_out.input_login_username(username)
            my_account_out.input_login_password(password)
            my_account_out.click_log_in_button()

        with allure.step("Make sure My Account page changed to logged in version"):
            assert my_account_in.check_if_logged_in(), "Valid credentials did not log in!"


@pytest.mark.usefixtures('driver')
@pytest.mark.regression
@pytest.mark.ui
class TestNegativeLoginUser:
        
    """
    Regression test suite for the login feature.
    Negative tests.
    """

    allure.title("Login as an invalid customer")
    @pytest.mark.parametrize("case", [
        pytest.param("invalid_email", id="invalid_email"),
        pytest.param("invalid_username", id="invalid_username"),
        pytest.param("invalid_password_u", id="invalid_password_u"),
        pytest.param("invalid_password_e", id="invalid_passwod_e"),
        pytest.param("empty_username", id="empty_username"),
        pytest.param("empty_password", id="empty_password")
    ])
    def test_login_username_empty(self, spawn_customers, data, case):
        """
        Tests log in with invalid credentials.
        """
        customer = spawn_customers(1)[0]
        valid_email = customer["email"]
        valid_username = customer["username"]
        valid_password = customer["_password"]

        if case == "invalid_email":
            username, password = data.random_email(), valid_password
        elif case == "invalid_username":
            username, password = data.random_word("mashup", 8), valid_password
        elif case == "invalid_password_u":
            username, password = valid_username, data.random_pass("mashup", 8)
        elif case == "invalid_password_e":
            username, password = valid_email, data.random_pass("mashup", 8)
        elif case == "empty_username":
            username, password = "", valid_password
        elif case == "empty_password":
            username, password = valid_username, ""
        
        my_account = MyAccountOut(self.driver)

        with allure.step("Go to My Account page"):
            my_account.go_to_my_account()
        
        with allure.step("Input invalid credentials and click log in"):
            my_account.input_login_username(username)
            my_account.input_login_password(password)
            my_account.click_log_in_button()

        with allure.step("Make sure error message appeared"):
            assert my_account.check_error_message_appeared(), "Error message did not appear!"

       


