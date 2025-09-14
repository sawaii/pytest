"""
WebDriver factory for creating and managing browser instances.
Supports Chrome, Firefox, and Edge browsers with proper configuration.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from typing import Optional
import os
import ssl
import certifi

from config.config import Config
from utilities.logger import get_logger

logger = get_logger(__name__)


class DriverFactory:
    """Factory class for creating WebDriver instances."""
    
    _instance = None
    _drivers = {}
    
    def __new__(cls):
        """Singleton pattern implementation."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def get_driver(self, browser: str = None, headless: bool = None) -> webdriver.Remote:
        """
        Get WebDriver instance for specified browser.
        
        Args:
            browser (str): Browser name (chrome, firefox, edge)
            headless (bool): Run browser in headless mode
            
        Returns:
            webdriver.Remote: WebDriver instance
            
        Raises:
            ValueError: If browser is not supported
        """
        browser = browser or Config.BROWSER
        headless = headless if headless is not None else Config.HEADLESS
        
        driver_key = f"{browser}_{headless}"
        
        if driver_key not in self._drivers:
            logger.info(f"Creating new {browser} driver instance (headless: {headless})")
            
            if browser.lower() == 'chrome':
                driver = self._create_chrome_driver(headless)
            elif browser.lower() == 'firefox':
                driver = self._create_firefox_driver(headless)
            elif browser.lower() == 'edge':
                driver = self._create_edge_driver(headless)
            else:
                raise ValueError(f"Unsupported browser: {browser}")
            
            self._configure_driver(driver)
            self._drivers[driver_key] = driver
            
        return self._drivers[driver_key]
    
    def _create_chrome_driver(self, headless: bool = False) -> webdriver.Chrome:
        """Create Chrome WebDriver instance."""
        try:
            options = ChromeOptions()
            
            # Add Chrome options
            for option in Config.get_browser_options('chrome'):
                options.add_argument(option)
            
            if headless:
                options.add_argument('--headless=new')
                options.add_argument('--disable-gpu')
            
            # Set window size
            width, height = Config.WINDOW_SIZE.split(',')
            options.add_argument(f'--window-size={width},{height}')
            
            # Create service - prefer system chromedriver first
            service = None
            try:
                # Try system chromedriver first (installed via brew)
                service = ChromeService()  # Uses chromedriver from PATH
                logger.info("Using system chromedriver from PATH")
            except Exception as e1:
                logger.warning(f"System chromedriver failed: {str(e1)}")
                # Try WebDriverManager as fallback
                try:
                    os.environ.setdefault('WDM_SSL_VERIFY', '0')
                    service = ChromeService(ChromeDriverManager().install())
                    logger.info("Using WebDriverManager chromedriver")
                except Exception as e2:
                    logger.error(f"WebDriverManager also failed: {str(e2)}")
                    raise Exception(f"Both system chromedriver and WebDriverManager failed. System error: {str(e1)}, WebDriverManager error: {str(e2)}")
            
            # Create driver
            driver = webdriver.Chrome(service=service, options=options)
            logger.info("Chrome driver created successfully")
            return driver
            
        except Exception as e:
            logger.error(f"Failed to create Chrome driver: {str(e)}")
            raise
    
    def _create_firefox_driver(self, headless: bool = False) -> webdriver.Firefox:
        """Create Firefox WebDriver instance."""
        try:
            options = FirefoxOptions()
            
            # Add Firefox options
            for option in Config.get_browser_options('firefox'):
                options.add_argument(option)
            
            if headless:
                options.add_argument('--headless')
            
            # Create service with WebDriverManager (handle SSL issues)
            try:
                os.environ.setdefault('WDM_SSL_VERIFY', '0')
                service = FirefoxService(GeckoDriverManager().install())
            except Exception as e:
                logger.warning(f"WebDriverManager failed: {str(e)}")
                # Try without WebDriverManager (use system geckodriver if available)
                try:
                    service = FirefoxService()  # Uses geckodriver from PATH
                    logger.info("Using system geckodriver from PATH")
                except Exception as e2:
                    logger.error(f"System geckodriver also failed: {str(e2)}")
                    raise Exception(f"Both WebDriverManager and system geckodriver failed. Original error: {str(e)}")
            
            # Create driver
            driver = webdriver.Firefox(service=service, options=options)
            logger.info("Firefox driver created successfully")
            return driver
            
        except Exception as e:
            logger.error(f"Failed to create Firefox driver: {str(e)}")
            raise
    
    def _create_edge_driver(self, headless: bool = False) -> webdriver.Edge:
        """Create Edge WebDriver instance."""
        try:
            options = EdgeOptions()
            
            # Add Edge options
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            if headless:
                options.add_argument('--headless')
            
            # Set window size
            width, height = Config.WINDOW_SIZE.split(',')
            options.add_argument(f'--window-size={width},{height}')
            
            # Create service
            service = EdgeService(EdgeChromiumDriverManager().install())
            
            # Create driver
            driver = webdriver.Edge(service=service, options=options)
            logger.info("Edge driver created successfully")
            return driver
            
        except Exception as e:
            logger.error(f"Failed to create Edge driver: {str(e)}")
            raise
    
    def _configure_driver(self, driver: webdriver.Remote) -> None:
        """Configure WebDriver with common settings."""
        try:
            # Set timeouts
            driver.implicitly_wait(Config.IMPLICIT_WAIT)
            driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
            
            # Maximize window if not headless
            if not Config.HEADLESS:
                driver.maximize_window()
            
            logger.info("Driver configured successfully")
            
        except Exception as e:
            logger.error(f"Failed to configure driver: {str(e)}")
            raise
    
    def quit_driver(self, browser: str = None, headless: bool = None) -> None:
        """
        Quit specific WebDriver instance.
        
        Args:
            browser (str): Browser name
            headless (bool): Headless mode flag
        """
        browser = browser or Config.BROWSER
        headless = headless if headless is not None else Config.HEADLESS
        driver_key = f"{browser}_{headless}"
        
        if driver_key in self._drivers:
            try:
                self._drivers[driver_key].quit()
                del self._drivers[driver_key]
                logger.info(f"Driver {driver_key} quit successfully")
            except Exception as e:
                logger.error(f"Failed to quit driver {driver_key}: {str(e)}")
    
    def quit_all_drivers(self) -> None:
        """Quit all WebDriver instances."""
        for driver_key, driver in self._drivers.copy().items():
            try:
                driver.quit()
                logger.info(f"Driver {driver_key} quit successfully")
            except Exception as e:
                logger.error(f"Failed to quit driver {driver_key}: {str(e)}")
        
        self._drivers.clear()
        logger.info("All drivers quit successfully")


# Global driver factory instance
driver_factory = DriverFactory()


def get_driver(browser: str = None, headless: bool = None) -> webdriver.Remote:
    """
    Convenience function to get WebDriver instance.
    
    Args:
        browser (str): Browser name
        headless (bool): Headless mode flag
        
    Returns:
        webdriver.Remote: WebDriver instance
    """
    return driver_factory.get_driver(browser, headless)


def quit_driver(browser: str = None, headless: bool = None) -> None:
    """
    Convenience function to quit WebDriver instance.
    
    Args:
        browser (str): Browser name
        headless (bool): Headless mode flag
    """
    driver_factory.quit_driver(browser, headless)


def quit_all_drivers() -> None:
    """Convenience function to quit all WebDriver instances."""
    driver_factory.quit_all_drivers()
