
import pytest
from selenium import webdriver
from utils.logger import logger

# Add a custom command-line option to select the browser
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Choose browser: chrome, firefox, or edge"
    )

# Fixture to initialize and close the selected browser
@pytest.fixture
def driver(request):

    # Get the browser name from the command line.
    # If no browser is specified, Chrome will be selected.
    browser = request.config.getoption("--browser")

    driver = None

    try:
        # Log which browser is starting
        logger.info(f"Starting {browser} browser")

        # Launch the selected browser
        if browser == "chrome":
            driver = webdriver.Chrome()

        elif browser == "firefox":
            driver = webdriver.Firefox()

        elif browser == "edge":
            driver = webdriver.Edge()

        else:
            raise ValueError(f"Unsupported browser: {browser}")

        # Maximize the browser window
        driver.maximize_window()

        # Provide the browser instance to the test
        yield driver

    except Exception as e:
        # Log browser or test execution exceptions
        logger.error(f"Browser error: {e}")
        raise

    finally:
        # Always close the browser after execution
        if driver:
            driver.quit()
            logger.info(f"{browser} browser closed successfully")

# Log the result of each test execution
def pytest_runtest_logreport(report):

    # Log only the actual test execution result
    if report.when == "call":

        if report.passed:
            logger.info(f"TEST PASSED: {report.nodeid}")

        elif report.failed:
            logger.error(f"TEST FAILED: {report.nodeid}")

        elif report.skipped:
            logger.warning(f"TEST SKIPPED: {report.nodeid}")

# Capture a screenshot whenever a test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    # Execute the test and get its result
    outcome = yield
    report = outcome.get_result()

    # Capture screenshots only when the test fails
    if report.when == "call" and report.failed:

        # Get the browser instance from the test
        driver = item.funcargs.get("driver")

        if driver:
            # Create screenshots folder if it does not exist
            import os
            os.makedirs("reports/screenshots", exist_ok=True)

            # Create screenshot filename using test name
            screenshot_path = (
                f"reports/screenshots/{item.name}_failed.png"
            )

            # Save the screenshot
            driver.save_screenshot(screenshot_path)

            # Log screenshot location
            logger.info(f"Failure screenshot saved: {screenshot_path}")