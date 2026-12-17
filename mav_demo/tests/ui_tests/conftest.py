"""
conftest.py for UI tests
"""
import os
import pytest
import allure
from dotenv import load_dotenv
from mav_demo.helpers.driver_helper import create_driver

load_dotenv()

@pytest.fixture
def driver(request):
    browser = os.environ.get("BROWSER", "chrome")
    d = create_driver(browser)
    request.cls.driver = d
    yield d
    d.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            is_frontend_test = "driver" in item.fixturenames
            if is_frontend_test:
                driver = item.funcargs.get("driver")
                if driver:
                    try:
                        allure.attach(
                            driver.get_screenshot_as_png(),
                            name="screenshot",
                            attachment_type=allure.attachment_type.PNG,
                        )
                    except Exception as e:
                        allure.attach(
                            f"Screenshot failed: {e}",
                            name="screenshot_error",
                            attachment_type=allure.attachment_type.TEXT,
                        )


