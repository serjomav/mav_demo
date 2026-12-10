import pytest
from mav_demo.ui.Pages_and_Locators.Pages.MyAccount import MyAccountOut
from mav_demo.ui.Pages_and_Locators.Pages.MyAccount import MyAccountIn


@pytest.mark.usefixtures('driver')
@pytest.mark.regression
@pytest.mark.login
class TestPositiveLoginUser:
    """
    Regression test suite for the login feature.
    Positive test.
    """
    @pytest.mark.tcid_vl1
    def test_login_valid_user(self):
        my_account_out = MyAccountOut(self.driver)
        my_account_in = MyAccountIn(self.driver)

        my_account_out.go_to_my_account()
        my_account_out.input_login_username("serjomav")
        my_account_out.input_login_password("1234")
        my_account_out.click_log_in_button()

        assert my_account_in.check_if_logged_in(), "Valid credentials did not log in!"

        

@pytest.mark.usefixtures('driver')
@pytest.mark.regression
class TestNegativeLoginUser:
        
    """
    Regression test suite for the login feature.
    Negative tests.
    """

    @pytest.mark.tcid_il1
    def test_login_username_empty(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        userpass = data.random_pass("mashup", 8)

        my_account.input_login_password(userpass)
        my_account.click_log_in_button()

        assert my_account.get_error_message_text() == "Error: Username is required.", "Wrong text in error, manual check needed."

    @pytest.mark.tcid_il2
    def test_login_username_too_short(self, data):
         my_account = MyAccountOut(self.driver)
         my_account.go_to_my_account()

         username = data.random_word("lowercase", 1)
         userpass = data.random_pass("mashup", 12)

         my_account.input_login_username(username)
         my_account.input_login_password(userpass)
         my_account.click_log_in_button()

         assert my_account.check_error_message(), "Error message did not come up!"

    @pytest.mark.tcid_il3
    def test_login_username_too_long(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        username = data.random_word("mashup", 100)
        userpass = data.random_pass("mashup", 12)

        my_account.input_login_username(username)
        my_account.input_login_password(userpass)
        my_account.click_log_in_button()

        assert my_account.check_error_message(), "Error message did not come up!"

    @pytest.mark.tcid_il4
    def test_login_username_unregistred(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        username = data.random_word("mashup", 12)
        userpass = data.random_pass("mashup", 12)

        my_account.input_login_username(username)
        my_account.input_login_password(userpass)
        my_account.click_log_in_button()

        assert my_account.check_error_message(), "Error message did not come up!"

    @pytest.mark.tcid_il5
    def test_login_password_empty(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        username = data.random_word("mashup", 12)

        my_account.input_login_username(username)
        my_account.click_log_in_button()

        assert my_account.get_error_message_text() == "Error: The password field is empty.", "Wrong text in error, manual check needed."

    @pytest.mark.tcid_il6
    def test_login_password_too_short(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        username = data.random_word("mashup", 12)
        userpass = data.random_pass("mashup", 1)

        my_account.input_login_username(username)
        my_account.input_login_password(userpass)
        my_account.click_log_in_button()

        assert my_account.check_error_message(), "Error message did not come up!"

    @pytest.mark.tcid_il7
    def test_login_password_too_long(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        username = data.random_word("mashup", 12)
        userpass = data.random_pass("mashup", 100)

        my_account.input_login_username(username)
        my_account.input_login_password(userpass)
        my_account.click_log_in_button()

        assert my_account.check_error_message(), "Error message did not come up!"

    @pytest.mark.tcid_il8
    def test_login_password_incorrect(self, data):
        my_account = MyAccountOut(self.driver)
        my_account.go_to_my_account()

        username = data.random_word("serjomav")
        userpass = data.random_pass("mashup", 12)

        my_account.input_login_username(username)
        my_account.input_login_password(userpass)
        my_account.click_log_in_button()

        assert my_account.check_error_message(), "Error message did not come up!"