"""
Screenshot helper utility for capturing and managing screenshots.
Provides functionality to take screenshots during test execution.
"""

import os
from datetime import datetime
from typing import Optional
from selenium.webdriver.remote.webdriver import WebDriver

from config.config import Config
from utilities.logger import get_logger

logger = get_logger(__name__)


class ScreenshotHelper:
    """Helper class for taking and managing screenshots."""
    
    def __init__(self, driver: WebDriver):
        """
        Initialize ScreenshotHelper with WebDriver instance.
        
        Args:
            driver (WebDriver): WebDriver instance
        """
        self.driver = driver
        self._ensure_screenshots_directory()
    
    def _ensure_screenshots_directory(self) -> None:
        """Ensure screenshots directory exists."""
        os.makedirs(Config.SCREENSHOTS_DIR, exist_ok=True)
    
    def take_screenshot(self, filename: str = None, description: str = None) -> str:
        """
        Take a screenshot and save it to screenshots directory.
        
        Args:
            filename (str): Custom filename for screenshot
            description (str): Description to include in filename
            
        Returns:
            str: Path to saved screenshot
        """
        try:
            # Generate filename if not provided
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                desc_part = f"_{description}" if description else ""
                filename = f"screenshot_{timestamp}{desc_part}.png"
            
            # Ensure filename has .png extension
            if not filename.endswith('.png'):
                filename += '.png'
            
            # Full path for screenshot
            screenshot_path = os.path.join(Config.SCREENSHOTS_DIR, filename)
            
            # Take screenshot
            success = self.driver.save_screenshot(screenshot_path)
            
            if success:
                logger.info(f"Screenshot saved: {screenshot_path}")
                return screenshot_path
            else:
                logger.error("Failed to save screenshot")
                return None
                
        except Exception as e:
            logger.error(f"Error taking screenshot: {str(e)}")
            return None
    
    def take_element_screenshot(self, element, filename: str = None, 
                              description: str = None) -> str:
        """
        Take a screenshot of specific element.
        
        Args:
            element: WebElement to screenshot
            filename (str): Custom filename for screenshot
            description (str): Description to include in filename
            
        Returns:
            str: Path to saved screenshot
        """
        try:
            # Generate filename if not provided
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                desc_part = f"_{description}" if description else ""
                filename = f"element_screenshot_{timestamp}{desc_part}.png"
            
            # Ensure filename has .png extension
            if not filename.endswith('.png'):
                filename += '.png'
            
            # Full path for screenshot
            screenshot_path = os.path.join(Config.SCREENSHOTS_DIR, filename)
            
            # Take element screenshot
            success = element.screenshot(screenshot_path)
            
            if success:
                logger.info(f"Element screenshot saved: {screenshot_path}")
                return screenshot_path
            else:
                logger.error("Failed to save element screenshot")
                return None
                
        except Exception as e:
            logger.error(f"Error taking element screenshot: {str(e)}")
            return None
    
    def take_full_page_screenshot(self, filename: str = None, 
                                 description: str = None) -> str:
        """
        Take a full page screenshot.
        
        Args:
            filename (str): Custom filename for screenshot
            description (str): Description to include in filename
            
        Returns:
            str: Path to saved screenshot
        """
        try:
            # Get original window size
            original_size = self.driver.get_window_size()
            
            # Get page dimensions
            page_width = self.driver.execute_script("return document.body.scrollWidth")
            page_height = self.driver.execute_script("return document.body.scrollHeight")
            
            # Set window size to page dimensions
            self.driver.set_window_size(page_width, page_height)
            
            # Generate filename if not provided
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                desc_part = f"_{description}" if description else ""
                filename = f"fullpage_screenshot_{timestamp}{desc_part}.png"
            
            # Take screenshot
            screenshot_path = self.take_screenshot(filename, None)
            
            # Restore original window size
            self.driver.set_window_size(original_size['width'], original_size['height'])
            
            if screenshot_path:
                logger.info(f"Full page screenshot saved: {screenshot_path}")
            
            return screenshot_path
            
        except Exception as e:
            logger.error(f"Error taking full page screenshot: {str(e)}")
            # Restore original window size in case of error
            try:
                self.driver.set_window_size(original_size['width'], original_size['height'])
            except:
                pass
            return None
    
    def take_screenshot_on_failure(self, test_name: str = None) -> Optional[str]:
        """
        Take screenshot on test failure.
        
        Args:
            test_name (str): Name of the failed test
            
        Returns:
            Optional[str]: Path to saved screenshot if enabled
        """
        if not Config.SCREENSHOT_ON_FAILURE:
            return None
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
            test_part = f"_{test_name}" if test_name else ""
            filename = f"failure_screenshot_{timestamp}{test_part}.png"
            
            screenshot_path = self.take_screenshot(filename, "failure")
            
            if screenshot_path:
                logger.info(f"Failure screenshot saved: {screenshot_path}")
            
            return screenshot_path
            
        except Exception as e:
            logger.error(f"Error taking failure screenshot: {str(e)}")
            return None
    
    def get_screenshot_as_base64(self) -> str:
        """
        Get screenshot as base64 string.
        
        Returns:
            str: Base64 encoded screenshot
        """
        try:
            screenshot_base64 = self.driver.get_screenshot_as_base64()
            logger.debug("Screenshot captured as base64")
            return screenshot_base64
        except Exception as e:
            logger.error(f"Error getting screenshot as base64: {str(e)}")
            return None
    
    def cleanup_old_screenshots(self, days: int = 7) -> None:
        """
        Clean up screenshots older than specified days.
        
        Args:
            days (int): Number of days to keep screenshots
        """
        try:
            import time
            
            current_time = time.time()
            cutoff_time = current_time - (days * 24 * 60 * 60)  # Convert days to seconds
            
            deleted_count = 0
            for filename in os.listdir(Config.SCREENSHOTS_DIR):
                file_path = os.path.join(Config.SCREENSHOTS_DIR, filename)
                
                if os.path.isfile(file_path):
                    file_time = os.path.getmtime(file_path)
                    if file_time < cutoff_time:
                        try:
                            os.remove(file_path)
                            deleted_count += 1
                            logger.debug(f"Deleted old screenshot: {filename}")
                        except Exception as e:
                            logger.error(f"Error deleting screenshot {filename}: {str(e)}")
            
            if deleted_count > 0:
                logger.info(f"Cleaned up {deleted_count} old screenshots")
            else:
                logger.debug("No old screenshots to clean up")
                
        except Exception as e:
            logger.error(f"Error cleaning up old screenshots: {str(e)}")
