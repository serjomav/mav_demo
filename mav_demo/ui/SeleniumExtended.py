from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import  expected_conditions as EC


class SeleniumExtended():

    def __init__(self, driver):
        self.driver = driver
        self.default_timeout = 10

    def _wait(self, timeout=None):
        """
        Returns a WebDriverWait instance after the timeout (given or default)
        To be used by every method to perform explicit waits and avoid flakiness.
        """

        timeout = timeout if timeout else self.default_timeout
        return WebDriverWait(self.driver, timeout)

    def wait_and_input_text(self, locator, text, timeout=None):
        """
        Clears and inputs given text in to a field (only if it is clickable).
        """

        element = self._wait(timeout).until(
            EC.element_to_be_clickable(locator),
            message=f"Could not input {text} in field with locator = {locator}. Element not interactable within timeout."
        )
        element.clear()
        element.send_keys(text)

    def wait_and_click(self, locator, timeout=None):
        """
        Clicks element (only if it is clickable).
        """

        self._wait(timeout).until(
            EC.element_to_be_clickable(locator),
            message=f"Could not click element with locator {locator}. Element not interactable within timeout."
        ).click()

    def wait_and_click_nth(self, locator, index, timeout=None):
        """
        Collects a list of elements on the page, then clicks the nth element, given by the index parameter.
        """

        elements = self._wait(timeout).until(
            EC.visibility_of_all_elements_located(locator),
            message=f"Elements {locator} never became visible within timeout."
        )
        
        element = elements[index]
        self._wait(timeout).until(
            EC.element_to_be_clickable(element),
            message=f"Element with {index} of {locator} never became clickable."
        ).click()
        
    def wait_and_get_text(self, locator, timeout=None):
        """
        Returns elements' text (only if it is visible).
        """
        
        element = self._wait(timeout).until(
            EC.visibility_of_element_located(locator),
            message=f"Could not get text from element with locator {locator}. Element not visible within timeout."
        )
        return element.text

    def wait_and_select_by_visible_text(self, locator, text, timeout=None):
        """
        Selects value from dropdown by its UI name (if the dropdown is clickable).
        """

        element = self._wait(timeout).until(
            EC.element_to_be_clickable(locator),
            message=f"Could not select from element with locator {locator}. Element not interactable within timeout."
        )
        Select(element).select_by_visible_text(text)

    def wait_for_element_to_be_clickable(self, locator, timeout=None):
        """
        Returns element if element is clickable.
        """

        return self._wait(timeout).until(
            EC.element_to_be_clickable(locator),
            message=f"Element with locator {locator} never became interactable within timeout."
        )
        
    def wait_for_element_to_contain_text(self, locator, text, timeout=None):
        """
        Returns True if element contains given text partially.
        """

        return self._wait(timeout).until(
            EC.text_to_be_present_in_element(locator, text),
            message=f"Element with locator {locator} never got partial text '{text}' within timeout."
        )

    def wait_for_element_to_have_exact_text(self, locator, text, timeout=None):
        """
        Returns True if element has given text exactly.
        """

        def _exact(driver):
            """
            Custom condition for .until - finds element by the locator and strips whitespaces from the borders
            and compares the result to what whas given, also stripped of whitespaces from the borders.
            """
            try:
                return driver.find_element(*locator).text.strip() == text.strip()
            except Exception:
                return False

        return self._wait(timeout).until(
            _exact,
            message=f"Element with locator {locator} never got exact text '{text}' within timeout." 
        )

    def wait_for_element_to_be_visible(self, locator, timeout=None):
        """
        Returns element if element is visible.
        """

        return self._wait(timeout).until(
            EC.visibility_of_element_located(locator),
            message=f"Element with locator {locator} never became visible within timeout."
        )

    def wait_for_elements_to_be_visible(self, locator, timeout=None):
        """
        Returns elements in a list if elements are visible
        """

        return self._wait(timeout).until(
            EC.visibility_of_all_elements_located(locator),
            message=f"Elements with locator {locator} never became visible within timeout"
        )

    def wait_for_element_to_be_invisible(self, locator, timeout=None):
        """
        Returns True if element is not visible.
        """

        return self._wait(timeout).until(
            EC.invisibility_of_element_located(locator),
            message=f"Element with locator {locator} never stopped being visible within timeout."
        )

    def wait_for_url_to_contain_text(self, text, timeout=None):
        """
        Returns True if URL contains given text.
        """
        
        return self._wait(timeout).until(
            EC.url_contains(text),
            message=f"URL never contained '{text}' within timeout."
        )

    def is_element_visible(self, locator, timeout=None):
        """
        Returns True if element is visible within timeout, False otherwise.
        """

        try:
            self._wait(timeout).until(
                EC.visibility_of_element_located(locator),
                message=f"Element with locator {locator} never became visible within timeout."
            )
            return True
        except TimeoutException:
            return False

    def is_element_clickable(self, locator, timeout=None):
        """
        Returns True if element is clickable within timeout, False otherwise.
        """

        try:
            self._wait(timeout).until(
                EC.element_to_be_clickable(locator),
                message=f"Element with locator {locator} never became clickable within timeout."
            )
            return True
        except TimeoutException:
            return False
