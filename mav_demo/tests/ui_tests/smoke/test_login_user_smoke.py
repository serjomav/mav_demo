import pytest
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
    
    def test_login_valid_user(self, test_user):
        """
        Tests login with valid credentials.
        """
        my_account_out = MyAccountOut(self.driver)
        my_account_in = MyAccountIn(self.driver)

        my_account_out.go_to_my_account()
        my_account_out.input_login_username(test_user["username"])
        my_account_out.input_login_password(test_user["password"]) 
        my_account_out.click_log_in_button()

        assert my_account_in.check_if_logged_in(), "Valid credentials did not log in!"


    def test_login_invalid_user(self, data):
        """
        Tests login with invalid credentials.
        """
        my_account_out = MyAccountOut(self.driver)

        my_account_out.go_to_my_account()

        username = data.random_word("lowercase", 12)
        userpass = data.random_pass("mashup",12)   

        my_account_out.input_login_username(username)
        my_account_out.input_login_password(userpass)
        my_account_out.click_log_in_button()
        
        assert my_account_out.get_error_message_text() != "", "No error shown for invalid login."
        