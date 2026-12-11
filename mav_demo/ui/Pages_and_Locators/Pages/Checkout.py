from mav_demo.ui.Pages_and_Locators.Locators.CheckoutLocators import CheckoutLocators
from mav_demo.ui.SeleniumExtended import SeleniumExtended
from mav_demo.helpers.config_helpers import get_base_url

class Checkout(CheckoutLocators):

    endpoint = "/checkout"

    def __init__(self, driver):
        self.driver = driver
        self.sl = SeleniumExtended(self.driver)

    def input_email(self, text):
        """
        Inputs a specific email in the email field.
        """

        self.sl.wait_and_input_text(self.EMAIL_INPUT, text)

    def input_name(self, text):
        """
        Inputs a specific name in the name field.
        """

        self.sl.wait_and_input_text(self.NAME_INPUT, text)

    def input_lastname(self, text):
        """
        Inputs a specific last name in the last name field.
        """

        self.sl.wait_and_input_text(self.LASTNAME_INPUT, text)

    def input_address(self, text):
        """
        Inputs a specific address in the address field.
        """

        self.sl.wait_and_input_text(self.ADDRESS_INPUT, text)

    def input_city(self, text):
        """
        Inputs a specific city in the city field.
        """

        self.sl.wait_and_input_text(self.CITY_INPUT, text)

    def input_country(self, text):
        """
        Inputs a specific country in the county field.
        """

        self.sl.wait_and_input_text(self.COUNTRY_INPUT, text)

    def input_postcode(self, text):
        """
        Inputs a specific postcode in the postcode field. A valid postcode is 6 digits.
        """

        self.sl.wait_and_input_text(self.POSTCODE_INPUT, text)

    def check_add_note(self):
        """
        Checks the checkbox to add a note to the order.
        """

        self.sl.wait_and_click(self.ADD_NOTE_CHECKBOX)

    def input_note(self, text):
        """
        Inputs a specific note in the note field.
        """

        self.sl.wait_and_input_text(self.ADD_NOTE_INPUT, text)

    def fill_checkout_form(self, email, name, lastname, address, city, country, postcode, note=None):
        """
        Fills the checkout form using the methods above.
        """

        self.input_email(email)
        self.input_name(name)
        self.input_lastname(lastname)
        self.input_address(address)
        self.input_city(city)
        self.input_country(country)
        self.input_postcode(postcode)
        if note:
            self.check_add_note()
            self.input_note(note)

    def place_order(self):
        """
        Places the order.
        """
        
        self.sl.wait_and_click(self.PLACE_ORDER_BUTTON)

    def order_received_in_message(self, text):
        """
        Checks if the 'Order received' message is shown.
        """

        self.sl.wait_for_element_to_contain_text(self.ORDER_RECEIVED, text)

    def get_order_id(self):
        """
        Returns the ID of the order.
        """

        return self.sl.wait_and_get_text(self.ORDER_ID)