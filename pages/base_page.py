"""
Base page class containing common functionality for all page objects.
Implements the Page Object Model pattern with reusable methods.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import List, Tuple, Optional, Union
import time

from config.config import Config
from utilities.logger import get_logger
from utilities.wait_helper import WaitHelper
from utilities.screenshot_helper import ScreenshotHelper

logger = get_logger(__name__)


class BasePage:
    """Base page class with common page operations."""
    
    def __init__(self, driver: WebDriver):
        """
        Initialize BasePage with WebDriver instance.
        
        Args:
            driver (WebDriver): WebDriver instance
        """
        self.driver = driver
        self.wait_helper = WaitHelper(driver)
        self.screenshot_helper = ScreenshotHelper(driver)
        self.actions = ActionChains(driver)
    
    # Navigation methods
    def navigate_to(self, url: str) -> None:
        """
        Navigate to specified URL.
        
        Args:
            url (str): URL to navigate to
        """
        try:
            logger.info(f"Navigating to: {url}")
            self.driver.get(url)
            logger.info(f"Successfully navigated to: {url}")
        except Exception as e:
            logger.error(f"Failed to navigate to {url}: {str(e)}")
            raise
    
    def get_current_url(self) -> str:
        """
        Get current page URL.
        
        Returns:
            str: Current URL
        """
        return self.driver.current_url
    
    def get_page_title(self) -> str:
        """
        Get current page title.
        
        Returns:
            str: Page title
        """
        return self.driver.title
    
    def refresh_page(self) -> None:
        """Refresh the current page."""
        logger.info("Refreshing page")
        self.driver.refresh()
    
    def go_back(self) -> None:
        """Navigate back to previous page."""
        logger.info("Navigating back")
        self.driver.back()
    
    def go_forward(self) -> None:
        """Navigate forward to next page."""
        logger.info("Navigating forward")
        self.driver.forward()
    
    # Element finding methods
    def find_element(self, locator: Tuple[str, str]) -> WebElement:
        """
        Find element by locator.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            WebElement: Found element
            
        Raises:
            NoSuchElementException: If element is not found
        """
        try:
            logger.debug(f"Finding element: {locator}")
            element = self.driver.find_element(*locator)
            logger.debug(f"Element found: {locator}")
            return element
        except NoSuchElementException:
            logger.error(f"Element not found: {locator}")
            raise
    
    def find_elements(self, locator: Tuple[str, str]) -> List[WebElement]:
        """
        Find multiple elements by locator.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            List[WebElement]: List of found elements
        """
        logger.debug(f"Finding elements: {locator}")
        elements = self.driver.find_elements(*locator)
        logger.debug(f"Found {len(elements)} elements: {locator}")
        return elements
    
    def is_element_present(self, locator: Tuple[str, str]) -> bool:
        """
        Check if element is present in DOM.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            bool: True if element is present
        """
        try:
            self.find_element(locator)
            return True
        except NoSuchElementException:
            return False
    
    def is_element_visible(self, locator: Tuple[str, str]) -> bool:
        """
        Check if element is visible.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            bool: True if element is visible
        """
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except NoSuchElementException:
            return False
    
    def is_element_enabled(self, locator: Tuple[str, str]) -> bool:
        """
        Check if element is enabled.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            bool: True if element is enabled
        """
        try:
            element = self.find_element(locator)
            return element.is_enabled()
        except NoSuchElementException:
            return False
    
    # Element interaction methods
    def click_element(self, locator: Tuple[str, str]) -> None:
        """
        Click element after waiting for it to be clickable.
        
        Args:
            locator (Tuple[str, str]): Element locator
        """
        try:
            logger.info(f"Clicking element: {locator}")
            element = self.wait_helper.wait_for_element_clickable(locator)
            element.click()
            logger.info(f"Successfully clicked element: {locator}")
        except TimeoutException:
            logger.error(f"Element not clickable: {locator}")
            raise
    
    def double_click_element(self, locator: Tuple[str, str]) -> None:
        """
        Double click element.
        
        Args:
            locator (Tuple[str, str]): Element locator
        """
        try:
            logger.info(f"Double clicking element: {locator}")
            element = self.wait_helper.wait_for_element_clickable(locator)
            self.actions.double_click(element).perform()
            logger.info(f"Successfully double clicked element: {locator}")
        except TimeoutException:
            logger.error(f"Element not clickable for double click: {locator}")
            raise
    
    def right_click_element(self, locator: Tuple[str, str]) -> None:
        """
        Right click element.
        
        Args:
            locator (Tuple[str, str]): Element locator
        """
        try:
            logger.info(f"Right clicking element: {locator}")
            element = self.wait_helper.wait_for_element_clickable(locator)
            self.actions.context_click(element).perform()
            logger.info(f"Successfully right clicked element: {locator}")
        except TimeoutException:
            logger.error(f"Element not clickable for right click: {locator}")
            raise
    
    def hover_over_element(self, locator: Tuple[str, str]) -> None:
        """
        Hover over element.
        
        Args:
            locator (Tuple[str, str]): Element locator
        """
        try:
            logger.info(f"Hovering over element: {locator}")
            element = self.wait_helper.wait_for_element_visible(locator)
            self.actions.move_to_element(element).perform()
            logger.info(f"Successfully hovered over element: {locator}")
        except TimeoutException:
            logger.error(f"Element not visible for hover: {locator}")
            raise
    
    def send_keys_to_element(self, locator: Tuple[str, str], text: str, 
                           clear_first: bool = True) -> None:
        """
        Send keys to element.
        
        Args:
            locator (Tuple[str, str]): Element locator
            text (str): Text to send
            clear_first (bool): Clear element before sending keys
        """
        try:
            logger.info(f"Sending keys to element: {locator}")
            element = self.wait_helper.wait_for_element_visible(locator)
            
            if clear_first:
                element.clear()
            
            element.send_keys(text)
            logger.info(f"Successfully sent keys to element: {locator}")
        except TimeoutException:
            logger.error(f"Element not visible for sending keys: {locator}")
            raise
    
    def get_element_text(self, locator: Tuple[str, str]) -> str:
        """
        Get text from element.
        
        Args:
            locator (Tuple[str, str]): Element locator
            
        Returns:
            str: Element text
        """
        try:
            logger.debug(f"Getting text from element: {locator}")
            element = self.wait_helper.wait_for_element_visible(locator)
            text = element.text
            logger.debug(f"Element text: '{text}' from {locator}")
            return text
        except TimeoutException:
            logger.error(f"Element not visible for getting text: {locator}")
            raise
    
    def get_element_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """
        Get attribute value from element.
        
        Args:
            locator (Tuple[str, str]): Element locator
            attribute (str): Attribute name
            
        Returns:
            str: Attribute value
        """
        try:
            logger.debug(f"Getting attribute '{attribute}' from element: {locator}")
            element = self.wait_helper.wait_for_element_present(locator)
            value = element.get_attribute(attribute)
            logger.debug(f"Attribute '{attribute}' value: '{value}' from {locator}")
            return value
        except TimeoutException:
            logger.error(f"Element not present for getting attribute: {locator}")
            raise
    
    # Select dropdown methods
    def select_dropdown_by_text(self, locator: Tuple[str, str], text: str) -> None:
        """
        Select dropdown option by visible text.
        
        Args:
            locator (Tuple[str, str]): Dropdown locator
            text (str): Visible text to select
        """
        try:
            logger.info(f"Selecting dropdown option by text '{text}': {locator}")
            element = self.wait_helper.wait_for_element_clickable(locator)
            select = Select(element)
            select.select_by_visible_text(text)
            logger.info(f"Successfully selected dropdown option by text '{text}': {locator}")
        except TimeoutException:
            logger.error(f"Dropdown not clickable: {locator}")
            raise
    
    def select_dropdown_by_value(self, locator: Tuple[str, str], value: str) -> None:
        """
        Select dropdown option by value.
        
        Args:
            locator (Tuple[str, str]): Dropdown locator
            value (str): Value to select
        """
        try:
            logger.info(f"Selecting dropdown option by value '{value}': {locator}")
            element = self.wait_helper.wait_for_element_clickable(locator)
            select = Select(element)
            select.select_by_value(value)
            logger.info(f"Successfully selected dropdown option by value '{value}': {locator}")
        except TimeoutException:
            logger.error(f"Dropdown not clickable: {locator}")
            raise
    
    def select_dropdown_by_index(self, locator: Tuple[str, str], index: int) -> None:
        """
        Select dropdown option by index.
        
        Args:
            locator (Tuple[str, str]): Dropdown locator
            index (int): Index to select
        """
        try:
            logger.info(f"Selecting dropdown option by index {index}: {locator}")
            element = self.wait_helper.wait_for_element_clickable(locator)
            select = Select(element)
            select.select_by_index(index)
            logger.info(f"Successfully selected dropdown option by index {index}: {locator}")
        except TimeoutException:
            logger.error(f"Dropdown not clickable: {locator}")
            raise
    
    # Window and frame methods
    def switch_to_window(self, window_handle: str) -> None:
        """
        Switch to window by handle.
        
        Args:
            window_handle (str): Window handle
        """
        logger.info(f"Switching to window: {window_handle}")
        self.driver.switch_to.window(window_handle)
    
    def get_window_handles(self) -> List[str]:
        """
        Get all window handles.
        
        Returns:
            List[str]: List of window handles
        """
        return self.driver.window_handles
    
    def close_current_window(self) -> None:
        """Close current window."""
        logger.info("Closing current window")
        self.driver.close()
    
    def switch_to_frame(self, locator: Union[Tuple[str, str], str, int]) -> None:
        """
        Switch to frame.
        
        Args:
            locator: Frame locator, name, or index
        """
        logger.info(f"Switching to frame: {locator}")
        self.wait_helper.wait_for_frame_and_switch(locator)
    
    def switch_to_default_content(self) -> None:
        """Switch back to default content."""
        logger.info("Switching to default content")
        self.driver.switch_to.default_content()
    
    # Alert methods
    def accept_alert(self) -> None:
        """Accept alert."""
        logger.info("Accepting alert")
        alert = self.wait_helper.wait_for_alert_present()
        alert.accept()
    
    def dismiss_alert(self) -> None:
        """Dismiss alert."""
        logger.info("Dismissing alert")
        alert = self.wait_helper.wait_for_alert_present()
        alert.dismiss()
    
    def get_alert_text(self) -> str:
        """
        Get alert text.
        
        Returns:
            str: Alert text
        """
        logger.info("Getting alert text")
        alert = self.wait_helper.wait_for_alert_present()
        return alert.text
    
    def send_keys_to_alert(self, text: str) -> None:
        """
        Send keys to alert.
        
        Args:
            text (str): Text to send
        """
        logger.info(f"Sending keys to alert: {text}")
        alert = self.wait_helper.wait_for_alert_present()
        alert.send_keys(text)
    
    # JavaScript methods
    def execute_javascript(self, script: str, *args) -> any:
        """
        Execute JavaScript code.
        
        Args:
            script (str): JavaScript code
            *args: Arguments to pass to script
            
        Returns:
            any: Script result
        """
        logger.debug(f"Executing JavaScript: {script}")
        return self.driver.execute_script(script, *args)
    
    def scroll_to_element(self, locator: Tuple[str, str]) -> None:
        """
        Scroll to element.
        
        Args:
            locator (Tuple[str, str]): Element locator
        """
        try:
            logger.info(f"Scrolling to element: {locator}")
            element = self.find_element(locator)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            logger.info(f"Successfully scrolled to element: {locator}")
        except NoSuchElementException:
            logger.error(f"Element not found for scrolling: {locator}")
            raise
    
    def scroll_to_top(self) -> None:
        """Scroll to top of page."""
        logger.info("Scrolling to top of page")
        self.execute_javascript("window.scrollTo(0, 0);")
    
    def scroll_to_bottom(self) -> None:
        """Scroll to bottom of page."""
        logger.info("Scrolling to bottom of page")
        self.execute_javascript("window.scrollTo(0, document.body.scrollHeight);")
    
    # Screenshot methods
    def take_screenshot(self, filename: str = None, description: str = None) -> str:
        """
        Take screenshot.
        
        Args:
            filename (str): Custom filename
            description (str): Description for filename
            
        Returns:
            str: Path to screenshot
        """
        return self.screenshot_helper.take_screenshot(filename, description)
    
    # Wait methods (delegated to WaitHelper)
    def wait_for_element_visible(self, locator: Tuple[str, str]) -> WebElement:
        """Wait for element to be visible."""
        return self.wait_helper.wait_for_element_visible(locator)
    
    def wait_for_element_clickable(self, locator: Tuple[str, str]) -> WebElement:
        """Wait for element to be clickable."""
        return self.wait_helper.wait_for_element_clickable(locator)
    
    def wait_for_text_in_element(self, locator: Tuple[str, str], text: str) -> bool:
        """Wait for text in element."""
        return self.wait_helper.wait_for_text_in_element(locator, text)
    
    def wait_for_title_contains(self, title: str) -> bool:
        """Wait for title to contain text."""
        return self.wait_helper.wait_for_title_contains(title)
    
    def wait_for_url_contains(self, url: str) -> bool:
        """Wait for URL to contain text."""
        return self.wait_helper.wait_for_url_contains(url)
