"""
conftest.py for UI tests
"""
import os
import pytest
from mav_demo.helpers.driver_helper import create_driver

@pytest.fixture()
def driver(request):
    browser = os.environ.get("BROWSER", "chrome")
    d = create_driver(browser)
    request.cls.driver = d
    yield
    d.quit()
