"""
conftest.py for both ui and api tests
"""
import os
import pytest
from dotenv import load_dotenv
from mav_demo.helpers.general_helpers import DataGenerators
from mav_demo.configs.general_configs import GeneralConfig

load_dotenv()

@pytest.fixture()
def data():
    return DataGenerators()

@pytest.fixture()
def config():
    return GeneralConfig

@pytest.fixture()
def test_user():
    username = os.environ.get("TEST_USER")
    password = os.environ.get("TEST_PASS")
    if not (username and password):
        pytest.fail("TEST_USER and TEST_PASS must be set in .env!")
    return {"username": username, "password": password}
    