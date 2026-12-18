import pytest
import allure
from mav_demo.ui.Pages_and_Locators.Pages.MyAccount import MyAccountOut, MyAccountIn


@pytest.mark.usefixtures('driver')
@pytest.mark.smoke
@pytest.mark.login
@pytest.mark.ui
class TestSmokeLoginUser:
    """
    Smoke tests for the login feature.
    Consists of one positive test and one negative test.
    """
    @allure.title("Login as a valid customer")
    def test_login_valid_user(self, spawn_customers):
        """
        Tests login with valid credentials.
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

    @allure.title("Login as an invalid user")
    def test_login_invalid_user(self, data):
        """
        Tests login with invalid credentials.
        """
        my_account_out = MyAccountOut(self.driver)

        with allure.step("Go to My Account page"):
            my_account_out.go_to_my_account()

        username = data.random_word("lowercase", 12)
        userpass = data.random_pass("mashup",12)   

        with allure.step("Input invalid credentials and click log in"):
            my_account_out.input_login_username(username)
            my_account_out.input_login_password(userpass)
            my_account_out.click_log_in_button()

        with allure.step("Make sure error message appeared"):
            assert my_account_out.get_error_message_text() != "", "No error shown for invalid login."
        