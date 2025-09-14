"""
Wait helper utility for Selenium WebDriver operations.
Provides various wait strategies and common wait conditions.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import Union, List, Tuple, Any
import time

from config.config import Config
from utilities.logger import get_logger

logger = get_logger(__name__)


class WaitHelper:
    """Helper class for WebDriver wait operations."""
    
    def __init__(self, driver, timeout: int = None):
        """
        Initialize WaitHelper with WebDriver instance.
        
        Args:
            driver: WebDriver instance
            timeout (int): Default timeout in seconds
        """
        self.driver = driver
        self.timeout = timeout or Config.EXPLICIT_WAIT
        self.wait = WebDriverWait(driver, self.timeout)
    
    def wait_for_element_visible(self, locator: Tuple[str, str]) -> WebElement:
        """
        Wait for element to be visible.
        
        Args:
            locator (Tuple[str, str]): Element locator (By.ID, "element_id")
            
        Returns:
            WebElement: The visible element
            
        Raises:
            TimeoutException: If element is not visible within timeout
        """
        try:
            logger.debug(f"Waiting for element to be visible: {locator}")
            element = self.wait.until(EC.visibility_of_element_located(locator))
            logger.debug(f"Element is visible: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not visible within {self.timeout}s: {locator}")
            raise
    
    def wait_for_element_clickable(self, locator: Tuple[str, str]) -> WebElement:
        """
        Wait for element to be clickable.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            WebElement: The clickable element
            
        Raises:
            TimeoutException: If element is not clickable within timeout
        """
        try:
            logger.debug(f"Waiting for element to be clickable: {locator}")
            element = self.wait.until(EC.element_to_be_clickable(locator))
            logger.debug(f"Element is clickable: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not clickable within {self.timeout}s: {locator}")
            raise
    
    def wait_for_element_present(self, locator: Tuple[str, str]) -> WebElement:
        """
        Wait for element to be present in DOM.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            WebElement: The present element
            
        Raises:
            TimeoutException: If element is not present within timeout
        """
        try:
            logger.debug(f"Waiting for element to be present: {locator}")
            element = self.wait.until(EC.presence_of_element_located(locator))
            logger.debug(f"Element is present: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not present within {self.timeout}s: {locator}")
            raise
    
    def wait_for_elements_present(self, locator: Tuple[str, str]) -> List[WebElement]:
        """
        Wait for elements to be present in DOM.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            List[WebElement]: List of present elements
            
        Raises:
            TimeoutException: If elements are not present within timeout
        """
        try:
            logger.debug(f"Waiting for elements to be present: {locator}")
            elements = self.wait.until(EC.presence_of_all_elements_located(locator))
            logger.debug(f"Elements are present: {locator} (count: {len(elements)})")
            return elements
        except TimeoutException:
            logger.error(f"Elements not present within {self.timeout}s: {locator}")
            raise
    
    def wait_for_element_invisible(self, locator: Tuple[str, str]) -> bool:
        """
        Wait for element to become invisible.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            bool: True if element becomes invisible
            
        Raises:
            TimeoutException: If element remains visible within timeout
        """
        try:
            logger.debug(f"Waiting for element to be invisible: {locator}")
            result = self.wait.until(EC.invisibility_of_element_located(locator))
            logger.debug(f"Element is invisible: {locator}")
            return result
        except TimeoutException:
            logger.error(f"Element still visible after {self.timeout}s: {locator}")
            raise
    
    def wait_for_text_in_element(self, locator: Tuple[str, str], text: str) -> bool:
        """
        Wait for specific text to appear in element.
        
        Args:
            locator (Tuple[str, str]): Element locator
            text (str): Expected text
            
        Returns:
            bool: True if text appears in element
            
        Raises:
            TimeoutException: If text doesn't appear within timeout
        """
        try:
            logger.debug(f"Waiting for text '{text}' in element: {locator}")
            result = self.wait.until(EC.text_to_be_present_in_element(locator, text))
            logger.debug(f"Text '{text}' found in element: {locator}")
            return result
        except TimeoutException:
            logger.error(f"Text '{text}' not found in element within {self.timeout}s: {locator}")
            raise
    
    def wait_for_title_contains(self, title: str) -> bool:
        """
        Wait for page title to contain specific text.
        
        Args:
            title (str): Expected title text
            
        Returns:
            bool: True if title contains text
            
        Raises:
            TimeoutException: If title doesn't contain text within timeout
        """
        try:
            logger.debug(f"Waiting for title to contain: {title}")
            result = self.wait.until(EC.title_contains(title))
            logger.debug(f"Title contains: {title}")
            return result
        except TimeoutException:
            logger.error(f"Title doesn't contain '{title}' within {self.timeout}s")
            raise
    
    def wait_for_url_contains(self, url: str) -> bool:
        """
        Wait for URL to contain specific text.
        
        Args:
            url (str): Expected URL text
            
        Returns:
            bool: True if URL contains text
            
        Raises:
            TimeoutException: If URL doesn't contain text within timeout
        """
        try:
            logger.debug(f"Waiting for URL to contain: {url}")
            result = self.wait.until(EC.url_contains(url))
            logger.debug(f"URL contains: {url}")
            return result
        except TimeoutException:
            logger.error(f"URL doesn't contain '{url}' within {self.timeout}s")
            raise
    
    def wait_for_alert_present(self) -> Any:
        """
        Wait for alert to be present.
        
        Returns:
            Alert: The alert object
            
        Raises:
            TimeoutException: If alert is not present within timeout
        """
        try:
            logger.debug("Waiting for alert to be present")
            alert = self.wait.until(EC.alert_is_present())
            logger.debug("Alert is present")
            return alert
        except TimeoutException:
            logger.error(f"Alert not present within {self.timeout}s")
            raise
    
    def wait_for_frame_and_switch(self, locator: Union[Tuple[str, str], str, int]) -> None:
        """
        Wait for frame to be available and switch to it.
        
        Args:
            locator: Frame locator, name, or index
            
        Raises:
            TimeoutException: If frame is not available within timeout
        """
        try:
            logger.debug(f"Waiting for frame and switching: {locator}")
            self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))
            logger.debug(f"Switched to frame: {locator}")
        except TimeoutException:
            logger.error(f"Frame not available within {self.timeout}s: {locator}")
            raise
    
    def wait_for_element_attribute_contains(self, locator: Tuple[str, str], 
                                          attribute: str, value: str) -> bool:
        """
        Wait for element attribute to contain specific value.
        
        Args:
            locator (Tuple[str, str]): Element locator
            attribute (str): Attribute name
            value (str): Expected attribute value
            
        Returns:
            bool: True if attribute contains value
            
        Raises:
            TimeoutException: If attribute doesn't contain value within timeout
        """
        def attribute_contains_value(driver):
            try:
                element = driver.find_element(*locator)
                actual_value = element.get_attribute(attribute)
                return value in (actual_value or "")
            except NoSuchElementException:
                return False
        
        try:
            logger.debug(f"Waiting for attribute '{attribute}' to contain '{value}' in element: {locator}")
            result = self.wait.until(attribute_contains_value)
            logger.debug(f"Attribute '{attribute}' contains '{value}' in element: {locator}")
            return result
        except TimeoutException:
            logger.error(f"Attribute '{attribute}' doesn't contain '{value}' within {self.timeout}s: {locator}")
            raise
    
    def hard_wait(self, seconds: float) -> None:
        """
        Hard wait (sleep) for specified seconds.
        
        Args:
            seconds (float): Number of seconds to wait
        """
        logger.debug(f"Hard wait for {seconds} seconds")
        time.sleep(seconds)
    
    def wait_for_custom_condition(self, condition_function, message: str = None) -> Any:
        """
        Wait for custom condition to be true.
        
        Args:
            condition_function: Function that returns True when condition is met
            message (str): Custom error message
            
        Returns:
            Any: Result of condition function
            
        Raises:
            TimeoutException: If condition is not met within timeout
        """
        try:
            logger.debug(f"Waiting for custom condition: {message or 'Custom condition'}")
            result = self.wait.until(condition_function)
            logger.debug(f"Custom condition met: {message or 'Custom condition'}")
            return result
        except TimeoutException:
            error_msg = message or "Custom condition not met"
            logger.error(f"{error_msg} within {self.timeout}s")
            raise TimeoutException(error_msg)
