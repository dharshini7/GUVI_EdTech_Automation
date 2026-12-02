import pytest
from selenium import webdriver
from utils.logger import logger

#add a custom command line option to select the browser

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Choose browser: chrome, firefox, or edge"
    )
# Fixture to initialise and close the selected browser
@pytest.fixture
def driver(request):
# Get the browser name from the command line, if no browser is specified chrome will be selected
    browser = request.config.getoption("--browser")
    driver = None

    try:
        # Log which browser is starting
        logger.info(f"Starting {browser} browser")
        # Launch chrome browser
        if browser == "chrome":
            driver = webdriver.Chrome()

        elif browser == "firefox":
            driver = webdriver.Firefox()

        elif browser == "edge":
            driver = webdriver.Edge()

        else:
            raise ValueError(f"Unsupported browser: {browser}")
# maximize thebrowser window
        driver.maximize_window()
        #provide the browser instance to the test
        yield driver

    except Exception as e:
        #log any browser or test execution exception
        logger.error(f"Browser error: {e}")
        raise

    finally:
        # always close the browser after execution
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

