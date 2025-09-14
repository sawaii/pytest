"""
Pytest configuration file with fixtures and hooks.
Contains shared fixtures and test configuration for the framework.
"""

import pytest
import os
import sys
from datetime import datetime

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from utilities.driver_factory import get_driver, quit_all_drivers
from utilities.logger import get_logger
from utilities.screenshot_helper import ScreenshotHelper
from config.config import Config

logger = get_logger(__name__)


def pytest_configure(config):
    """Configure pytest with custom settings."""
    # Create reports directory
    os.makedirs(Config.REPORTS_DIR, exist_ok=True)
    
    # Create logs directory
    logs_dir = os.path.join(Config.PROJECT_ROOT, 'logs')
    os.makedirs(logs_dir, exist_ok=True)
    
    # Register custom markers
    config.addinivalue_line("markers", "smoke: mark test as smoke test")
    config.addinivalue_line("markers", "regression: mark test as regression test") 
    config.addinivalue_line("markers", "critical: mark test as critical test")
    config.addinivalue_line("markers", "login: mark test as login functionality test")
    config.addinivalue_line("markers", "search: mark test as search functionality test")
    config.addinivalue_line("markers", "ui: mark test as UI test")
    config.addinivalue_line("markers", "api: mark test as API test")
    config.addinivalue_line("markers", "slow: mark test as slow running test")
    
    logger.info("Pytest configuration completed")


def pytest_sessionstart(session):
    """Called after the Session object has been created."""
    logger.info("Starting test session")
    logger.info(f"Test configuration: {Config.get_all_config()}")


def pytest_sessionfinish(session, exitstatus):
    """Called after whole test run finished."""
    logger.info(f"Test session finished with exit status: {exitstatus}")
    
    # Clean up all drivers
    try:
        quit_all_drivers()
        logger.info("All drivers quit successfully")
    except Exception as e:
        logger.error(f"Error quitting drivers: {str(e)}")


@pytest.fixture(scope="session")
def browser_config():
    """Browser configuration fixture."""
    return {
        'browser': Config.BROWSER,
        'headless': Config.HEADLESS,
        'implicit_wait': Config.IMPLICIT_WAIT,
        'explicit_wait': Config.EXPLICIT_WAIT,
        'page_load_timeout': Config.PAGE_LOAD_TIMEOUT
    }


@pytest.fixture(scope="function")
def driver():
    """
    WebDriver fixture that provides a fresh driver instance for each test.
    
    Yields:
        WebDriver: Driver instance for the test
    """
    logger.info("Creating WebDriver instance for test")
    
    # Get driver instance
    driver_instance = get_driver()
    
    yield driver_instance
    
    # Take screenshot on failure if configured
    test_failed = hasattr(driver_instance, '_test_failed') and driver_instance._test_failed
    if test_failed and Config.SCREENSHOT_ON_FAILURE:
        try:
            screenshot_helper = ScreenshotHelper(driver_instance)
            test_name = os.environ.get('PYTEST_CURRENT_TEST', 'unknown_test')
            screenshot_helper.take_screenshot_on_failure(test_name)
        except Exception as e:
            logger.error(f"Error taking failure screenshot: {str(e)}")
    
    logger.info("WebDriver fixture cleanup completed")


@pytest.fixture(scope="class")
def class_driver():
    """
    WebDriver fixture that provides a driver instance for entire test class.
    
    Yields:
        WebDriver: Driver instance for the test class
    """
    logger.info("Creating WebDriver instance for test class")
    
    # Get driver instance
    driver_instance = get_driver()
    
    yield driver_instance
    
    logger.info("Class WebDriver fixture cleanup completed")


@pytest.fixture(scope="session")
def session_driver():
    """
    WebDriver fixture that provides a driver instance for entire test session.
    
    Yields:
        WebDriver: Driver instance for the test session
    """
    logger.info("Creating WebDriver instance for test session")
    
    # Get driver instance
    driver_instance = get_driver()
    
    yield driver_instance
    
    logger.info("Session WebDriver fixture cleanup completed")


@pytest.fixture
def screenshot_helper(driver):
    """
    Screenshot helper fixture.
    
    Args:
        driver: WebDriver fixture
        
    Returns:
        ScreenshotHelper: Screenshot helper instance
    """
    return ScreenshotHelper(driver)


@pytest.fixture
def test_data():
    """Test data fixture."""
    from data.test_data import TestData
    return TestData


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test results and take screenshots on failure.
    
    Args:
        item: Test item
        call: Test call information
    """
    outcome = yield
    rep = outcome.get_result()
    
    # Set test result on driver for screenshot capability
    if 'driver' in item.fixturenames:
        driver = item.funcargs.get('driver')
        if driver:
            driver._test_failed = rep.failed
    
    # Log test results
    if rep.when == "call":
        if rep.passed:
            logger.info(f"Test PASSED: {item.name}")
        elif rep.failed:
            logger.error(f"Test FAILED: {item.name}")
            logger.error(f"Failure reason: {rep.longrepr}")
        elif rep.skipped:
            logger.warning(f"Test SKIPPED: {item.name}")


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    """
    Hook called before test setup.
    
    Args:
        item: Test item
    """
    test_name = item.name
    test_class = item.cls.__name__ if item.cls else "No Class"
    test_module = item.module.__name__
    
    logger.info(f"Setting up test: {test_module}::{test_class}::{test_name}")
    
    # Set environment variable for current test (useful for screenshots)
    os.environ['PYTEST_CURRENT_TEST'] = f"{test_module}::{test_class}::{test_name}"


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_teardown(item):
    """
    Hook called after test teardown.
    
    Args:
        item: Test item
    """
    logger.info(f"Tearing down test: {item.name}")




# Command line options
def pytest_addoption(parser):
    """Add command line options."""
    parser.addoption(
        "--browser", 
        action="store", 
        default="chrome",
        help="Browser to use for tests (chrome, firefox, edge)"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run tests in headless mode"
    )
    parser.addoption(
        "--base-url",
        action="store",
        default="https://www.google.com",
        help="Base URL for tests"
    )


@pytest.fixture(scope="session")
def cmd_options(request):
    """Fixture to access pytest command line options."""
    return {
        'browser': request.config.getoption("--browser"),
        'headless': request.config.getoption("--headless"),
        'base_url': request.config.getoption("--base-url")
    }


# Performance monitoring fixture
@pytest.fixture
def performance_monitor():
    """Performance monitoring fixture."""
    import time
    
    class PerformanceMonitor:
        def __init__(self):
            self.start_time = None
            self.end_time = None
        
        def start(self):
            self.start_time = time.time()
            logger.info("Performance monitoring started")
        
        def stop(self):
            self.end_time = time.time()
            duration = self.end_time - self.start_time
            logger.info(f"Performance monitoring stopped. Duration: {duration:.2f} seconds")
            return duration
        
        def get_duration(self):
            if self.start_time and self.end_time:
                return self.end_time - self.start_time
            return None
    
    return PerformanceMonitor()


# Database fixture (if needed)
@pytest.fixture(scope="session")
def database_connection():
    """Database connection fixture."""
    # This is a placeholder for database connectivity
    # Implement actual database connection as needed
    logger.info("Database connection fixture - placeholder")
    yield None
    logger.info("Database connection cleanup - placeholder")


# API client fixture (if needed)
@pytest.fixture(scope="session")
def api_client():
    """API client fixture."""
    # This is a placeholder for API client
    # Implement actual API client as needed
    logger.info("API client fixture - placeholder")
    yield None
    logger.info("API client cleanup - placeholder")
