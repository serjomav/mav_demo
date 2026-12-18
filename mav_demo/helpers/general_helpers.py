import random
import string


class BaseGenerators:
    """
    Base class for DataGenerators class to inherit.
    """
    def random_letters(self, length: int = 6):
        return "".join(random.choices(string.ascii_letters, k=length))

    def random_lower_letters(self, length: int = 6):
        return "".join(random.choices(string.ascii_lowercase, k=length))

    def random_upper_letters(self, length: int = 6):
        return "".join(random.choices(string.ascii_uppercase, k=length))       

    def random_numbers(self, length: int = 6):
        return "".join(random.choices(string.digits, k=length))

    def random_symbols(self, length: int = 6):
        return "".join(random.choices(string.punctuation, k=length))
    
    def random_numbers_and_letters(self, length: int = 6):
        population = string.ascii_letters + string.digits
        return "".join(random.choices(population, k=length))

    def random_symbols_numbers_and_letters(self, length: int = 6):
        population = string.ascii_letters + string.digits + string.punctuation
        return "".join(random.choices(population, k=length))
        
class DataGenerators(BaseGenerators):

    def random_email(self, email_prefix: str = "test_", email_postfix: str = "@mav.mav", length: int = 6):
        """
        Generates a random email.
        email_prefix: str, default is 'test_'
        email_postfix: str, default is '@mav.mav'
        length: int, default is 6
        """
        return email_prefix + self.random_lower_letters(length) + email_postfix
        

    def random_word(self, result_type: str, length: int = 6):
        """
        Generates a random word with no spaces.
        result_type: mashup | lowercase | uppercase | capitalize
        length: int, default is 6
        """
        if result_type == "mashup":
            return self.random_letters(length)
        elif result_type == "lowercase":
            return self.random_lower_letters(length)
        elif result_type == "uppercase":
            return self.random_upper_letters(length)
        elif result_type == "capitalize":
            return self.random_lower_letters(length).capitalize()
        else:
            raise ValueError(f"Result type '{result_type}' not supported. Please use 'mashup', 'lowercase', 'uppercase' or 'capitalize'.")

    def random_pass(self, result_type: str, length: int = 6):
        """
        Generates a random password.
        result_type: mashup | letters | numbers | symbols
        length: int, default is 6
        """
        if result_type == "mashup":
            return self.random_symbols_numbers_and_letters(length)
        elif result_type == "letters":
            return self.random_letters(length)
        elif result_type == "numbers":
            return self.random_numbers(length)
        elif result_type == "symbols":
            return self.random_symbols(length)
        else:
            raise ValueError(f"Result type {result_type} not supported. Please use 'mashup', 'letters', 'numbers' or 'symbols'.")

    def random_percent(self):
        """
        Generates a random percent from 1 to 100 as a string, e.g. '12,34';
        """
        return f"{random.uniform(1, 100):.2f}"

    def random_price(self):
        """
        Generates a random number from 500 to 5000 as a string, e.g. '1234,56';
        """
        return f"{random.uniform(500, 5000):.2f}"
