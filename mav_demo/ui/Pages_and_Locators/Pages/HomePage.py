from mav_demo.ui.Pages_and_Locators.Locators.HomePageLocators import HomePageLocators
from mav_demo.ui.SeleniumExtended import SeleniumExtended
from mav_demo.helpers.config_helpers import get_base_url


class HomePage(HomePageLocators):

    def __init__(self, driver):
        self.driver = driver
        self.sl = SeleniumExtended(self.driver)

    def go_to_home_page(self):
        """
        Goes to the Home page URL.
        """
        home_url = get_base_url()
        self.driver.get(home_url)

    def sort_items(self, text):
        """
        Sorts the products. 
        Valid select options for sorting are: 
        "Default sotring", "Sort by popularity", "Sort by average rating",
        "Sort by latest", "Sort by price: low to high", "Sort by price: high to low".
        """
        self.sl.wait_and_select_by_visible_text(self.TOP_SELECT_SORT, text)
             
    def go_to_any_product(self, index: int):
        """
        Goes to a specific product, which is given in the [index] parameter. Valid indexes are 0 - 15 for the first page.
        """
        self.sl.wait_and_click_nth(self.ANY_PRODUCT, index)

    def go_to_product_by_name(self, name):
        """
        Goes to a specific product, which is given in the [name] parameter.
        """
        self.sl.wait_and_click(self.product_by_name(name))
    
    def add_any_product_to_cart(self, index: int):
        """
        Adds a specific product to the cart, which is given in the [index] parameter. Valid indexes are 0 - 15.
        """
        self.sl.wait_and_click_nth(self.ANY_ADD_TO_CART, index)

    def add_product_to_cart_by_name(self, name):
        """
        Adds a specific product to the cart, which is given in the [name] parameter.
        """
        self.sl.wait_and_click(self.add_to_cart_by_name(name))

    def go_to_album(self):
        """
        Goes to the album product page
        """
        self.sl.wait_and_click(self.PRODUCT_ALBUM)

    def go_to_beanie(self):
        """
        Goes to the beanie product page
        """
        self.sl.wait_and_click(self.PRODUCT_BEANIE)

    def go_to_belt(self):
        """
        Goes to the belt product page
        """
        self.sl.wait_and_click(self.PRODUCT_BELT)

    def go_to_cap(self):
        """
        Goes to the cap product page
        """
        self.sl.wait_and_click(self.PRODUCT_CAP)

    def add_album_to_cart(self):
        """
        Adds the album to the cart
        """
        self.sl.wait_and_click(self.ALBUM_ADD_TO_CART)

    def add_beanie_to_cart(self):
        """
        Adds the beanie to the cart
        """
        self.sl.wait_and_click(self.BEANIE_ADD_TO_CART)

    def add_belt_to_cart(self):
        """
        Adds the belt to the cart
        """
        self.sl.wait_and_click(self.BELT_ADD_TO_CART)

    def add_cap_to_cart(self):
        """
        Adds the cap to the cart
        """
        self.sl.wait_and_click(self.CAP_ADD_TO_CART)

    def go_to_next_page(self):
        """
        Goes to next page by clicking the ">" button on the page
        """
        self.sl.wait_and_click(self.TOP_NEXT_PAGE)
    