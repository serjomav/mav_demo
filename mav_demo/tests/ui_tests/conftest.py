"""
conftest.py for UI tests
"""
import os
import pytest
from dotenv import load_dotenv
from mav_demo.helpers.driver_helper import create_driver

load_dotenv()

@pytest.fixture()
def driver(request):
    browser = os.environ.get("BROWSER", "chrome")
    d = create_driver(browser)
    request.cls.driver = d
    yield d
    d.quit()

