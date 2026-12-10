"""
conftest.py for both ui and api tests
"""
import pytest
from mav_demo.helpers.general_helpers import DataGenerators
from mav_demo.configs.general_configs import GeneralConfig

@pytest.fixture()
def data():
    return DataGenerators()

@pytest.fixture()
def config():
    return GeneralConfig
