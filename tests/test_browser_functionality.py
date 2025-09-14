"""
Browser functionality tests.
Tests for basic browser operations and WebDriver functionality.
"""

import pytest
import time
from pages.base_page import BasePage
from utilities.logger import get_logger

logger = get_logger(__name__)


class TestBrowserFunctionality:
    """Test class for basic browser functionality."""
    
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        """Setup base page for each test."""
        self.base_page = BasePage(driver)
    
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_browser_navigation(self, driver):
        """Test basic browser navigation functions."""
        logger.info("Testing browser navigation functionality")
        
        # Navigate to Google
        google_url = "https://www.google.com"
        self.base_page.navigate_to(google_url)
        
        # Verify current URL
        current_url = self.base_page.get_current_url()
        assert "google.com" in current_url, f"Expected Google URL, got: {current_url}"
        
        # Navigate to GitHub
        github_url = "https://github.com"
        self.base_page.navigate_to(github_url)
        
        # Verify navigation
        current_url = self.base_page.get_current_url()
        assert "github.com" in current_url, f"Expected GitHub URL, got: {current_url}"
        
        # Test back navigation
        self.base_page.go_back()
        time.sleep(2)
        
        current_url = self.base_page.get_current_url()
        assert "google.com" in current_url, "Back navigation failed"
        
        # Test forward navigation
        self.base_page.go_forward()
        time.sleep(2)
        
        current_url = self.base_page.get_current_url()
        assert "github.com" in current_url, "Forward navigation failed"
        
        logger.info("Browser navigation test completed successfully")
    
    @pytest.mark.smoke
    @pytest.mark.ui
    def test_page_title_and_url(self, driver):
        """Test getting page title and URL."""
        logger.info("Testing page title and URL retrieval")
        
        # Navigate to Google
        self.base_page.navigate_to("https://www.google.com")
        
        # Test page title
        title = self.base_page.get_page_title()
        assert isinstance(title, str), "Page title should be a string"
        assert len(title) > 0, "Page title should not be empty"
        assert "Google" in title, f"Expected 'Google' in title, got: {title}"
        
        # Test current URL
        url = self.base_page.get_current_url()
        assert isinstance(url, str), "URL should be a string"
        assert url.startswith("https://"), "URL should start with https://"
        assert "google.com" in url, f"Expected 'google.com' in URL, got: {url}"
        
        logger.info(f"Page title: {title}")
        logger.info(f"Current URL: {url}")
        logger.info("Page title and URL test completed successfully")
    
    @pytest.mark.ui
    def test_page_refresh(self, driver):
        """Test page refresh functionality."""
        logger.info("Testing page refresh functionality")
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        
        # Get initial URL and title
        initial_url = self.base_page.get_current_url()
        initial_title = self.base_page.get_page_title()
        
        # Refresh page
        self.base_page.refresh_page()
        time.sleep(2)
        
        # Get URL and title after refresh
        refreshed_url = self.base_page.get_current_url()
        refreshed_title = self.base_page.get_page_title()
        
        # Verify page refreshed (URL should be same or similar)
        assert "google.com" in refreshed_url, "Page refresh failed - not on expected page"
        assert refreshed_title == initial_title, "Page title changed after refresh"
        
        logger.info("Page refresh test completed successfully")
    
    @pytest.mark.ui
    def test_javascript_execution(self, driver):
        """Test JavaScript execution functionality."""
        logger.info("Testing JavaScript execution")
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        
        # Test simple JavaScript execution
        result = self.base_page.execute_javascript("return document.title;")
        assert isinstance(result, str), "JavaScript should return a string"
        assert "Google" in result, f"Unexpected JavaScript result: {result}"
        
        # Test JavaScript with parameters
        result = self.base_page.execute_javascript("return arguments[0] + arguments[1];", 5, 10)
        assert result == 15, f"JavaScript calculation failed, expected 15, got: {result}"
        
        # Test getting page dimensions
        width = self.base_page.execute_javascript("return window.innerWidth;")
        height = self.base_page.execute_javascript("return window.innerHeight;")
        
        assert isinstance(width, int), "Window width should be an integer"
        assert isinstance(height, int), "Window height should be an integer"
        assert width > 0, "Window width should be positive"
        assert height > 0, "Window height should be positive"
        
        logger.info(f"Window dimensions: {width}x{height}")
        logger.info("JavaScript execution test completed successfully")
    
    @pytest.mark.ui
    def test_scroll_functionality(self, driver):
        """Test page scrolling functionality."""
        logger.info("Testing scroll functionality")
        
        # Navigate to a page with content
        self.base_page.navigate_to("https://github.com")
        time.sleep(3)  # Wait for page to load
        
        # Test scroll to top
        self.base_page.scroll_to_top()
        time.sleep(1)
        
        # Get initial scroll position
        initial_scroll = self.base_page.execute_javascript("return window.pageYOffset;")
        assert initial_scroll == 0, "Should be at top of page"
        
        # Test scroll to bottom
        self.base_page.scroll_to_bottom()
        time.sleep(2)
        
        # Verify scroll position changed
        bottom_scroll = self.base_page.execute_javascript("return window.pageYOffset;")
        assert bottom_scroll > initial_scroll, "Should have scrolled down"
        
        # Test scroll back to top
        self.base_page.scroll_to_top()
        time.sleep(1)
        
        final_scroll = self.base_page.execute_javascript("return window.pageYOffset;")
        assert final_scroll == 0, "Should be back at top of page"
        
        logger.info("Scroll functionality test completed successfully")
    
    @pytest.mark.ui
    def test_screenshot_functionality(self, driver, screenshot_helper):
        """Test screenshot capture functionality."""
        logger.info("Testing screenshot functionality")
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        time.sleep(2)
        
        # Take screenshot using page method
        screenshot_path = self.base_page.take_screenshot(description="test_browser_functionality")
        
        assert screenshot_path is not None, "Screenshot path should not be None"
        assert isinstance(screenshot_path, str), "Screenshot path should be a string"
        assert screenshot_path.endswith('.png'), "Screenshot should be PNG format"
        
        # Verify file exists
        import os
        assert os.path.exists(screenshot_path), f"Screenshot file not found: {screenshot_path}"
        
        # Verify file size is reasonable (not empty)
        file_size = os.path.getsize(screenshot_path)
        assert file_size > 1000, f"Screenshot file too small: {file_size} bytes"
        
        logger.info(f"Screenshot saved: {screenshot_path} (size: {file_size} bytes)")
        logger.info("Screenshot functionality test completed successfully")
    
    @pytest.mark.ui
    def test_window_operations(self, driver):
        """Test window operations."""
        logger.info("Testing window operations")
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        
        # Get initial window handle
        initial_handles = self.base_page.get_window_handles()
        assert len(initial_handles) >= 1, "Should have at least one window handle"
        
        initial_handle = initial_handles[0]
        
        # Test getting current window handle
        current_handle = driver.current_window_handle
        assert current_handle == initial_handle, "Current handle should match initial handle"
        
        # Open new tab using JavaScript
        self.base_page.execute_javascript("window.open('https://github.com', '_blank');")
        time.sleep(3)
        
        # Get updated window handles
        updated_handles = self.base_page.get_window_handles()
        assert len(updated_handles) > len(initial_handles), "Should have more window handles after opening new tab"
        
        # Switch to new window
        new_handle = None
        for handle in updated_handles:
            if handle != initial_handle:
                new_handle = handle
                break
        
        assert new_handle is not None, "New window handle should be found"
        
        # Switch to new window
        self.base_page.switch_to_window(new_handle)
        time.sleep(2)
        
        # Verify we're on the new page
        current_url = self.base_page.get_current_url()
        assert "github.com" in current_url, f"Should be on GitHub page, got: {current_url}"
        
        # Close current window
        self.base_page.close_current_window()
        
        # Switch back to original window
        self.base_page.switch_to_window(initial_handle)
        
        # Verify we're back on original page
        current_url = self.base_page.get_current_url()
        assert "google.com" in current_url, f"Should be back on Google page, got: {current_url}"
        
        logger.info("Window operations test completed successfully")
    
    @pytest.mark.ui
    def test_browser_performance(self, driver, performance_monitor):
        """Test browser performance metrics."""
        logger.info("Testing browser performance")
        
        # Start performance monitoring
        performance_monitor.start()
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        
        # Stop performance monitoring
        load_time = performance_monitor.stop()
        
        # Assert reasonable load time
        max_load_time = 10.0  # seconds
        assert load_time < max_load_time, f"Page load took too long: {load_time:.2f}s (max: {max_load_time}s)"
        
        # Test JavaScript performance
        performance_monitor.start()
        
        # Execute some JavaScript operations
        for i in range(10):
            self.base_page.execute_javascript(f"return {i} * 2;")
        
        js_time = performance_monitor.stop()
        
        # Assert reasonable JavaScript execution time
        max_js_time = 1.0  # seconds
        assert js_time < max_js_time, f"JavaScript execution took too long: {js_time:.2f}s (max: {max_js_time}s)"
        
        logger.info(f"Page load time: {load_time:.2f}s, JavaScript time: {js_time:.2f}s")
        logger.info("Browser performance test completed successfully")


class TestBrowserCompatibility:
    """Test browser compatibility and features."""
    
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        """Setup base page for each test."""
        self.base_page = BasePage(driver)
    
    @pytest.mark.ui
    def test_user_agent_detection(self, driver):
        """Test user agent detection."""
        logger.info("Testing user agent detection")
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        
        # Get user agent
        user_agent = self.base_page.execute_javascript("return navigator.userAgent;")
        
        assert isinstance(user_agent, str), "User agent should be a string"
        assert len(user_agent) > 0, "User agent should not be empty"
        
        # Check for expected browser indicators
        user_agent_lower = user_agent.lower()
        browser_found = any(browser in user_agent_lower for browser in ['chrome', 'firefox', 'safari', 'edge'])
        assert browser_found, f"No recognized browser in user agent: {user_agent}"
        
        logger.info(f"User agent: {user_agent}")
        logger.info("User agent detection test completed successfully")
    
    @pytest.mark.ui
    def test_viewport_and_dimensions(self, driver):
        """Test viewport and browser dimensions."""
        logger.info("Testing viewport and dimensions")
        
        # Navigate to a page
        self.base_page.navigate_to("https://www.google.com")
        
        # Get viewport dimensions
        viewport_width = self.base_page.execute_javascript("return document.documentElement.clientWidth;")
        viewport_height = self.base_page.execute_javascript("return document.documentElement.clientHeight;")
        
        # Get window dimensions
        window_width = self.base_page.execute_javascript("return window.innerWidth;")
        window_height = self.base_page.execute_javascript("return window.innerHeight;")
        
        # Get screen dimensions
        screen_width = self.base_page.execute_javascript("return screen.width;")
        screen_height = self.base_page.execute_javascript("return screen.height;")
        
        # Validate dimensions
        assert isinstance(viewport_width, int) and viewport_width > 0, "Viewport width should be positive integer"
        assert isinstance(viewport_height, int) and viewport_height > 0, "Viewport height should be positive integer"
        assert isinstance(window_width, int) and window_width > 0, "Window width should be positive integer"
        assert isinstance(window_height, int) and window_height > 0, "Window height should be positive integer"
        assert isinstance(screen_width, int) and screen_width > 0, "Screen width should be positive integer"
        assert isinstance(screen_height, int) and screen_height > 0, "Screen height should be positive integer"
        
        # Logical checks
        assert viewport_width <= screen_width, "Viewport width should not exceed screen width"
        assert viewport_height <= screen_height, "Viewport height should not exceed screen height"
        
        logger.info(f"Viewport: {viewport_width}x{viewport_height}")
        logger.info(f"Window: {window_width}x{window_height}")
        logger.info(f"Screen: {screen_width}x{screen_height}")
        logger.info("Viewport and dimensions test completed successfully")
