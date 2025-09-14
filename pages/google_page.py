"""
Google search page object implementation.
Contains locators and methods for Google search functionality.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from typing import List

from pages.base_page import BasePage
from utilities.logger import get_logger

logger = get_logger(__name__)


class GooglePage(BasePage):
    """Google search page object."""
    
    # Page URL
    URL = "https://www.google.com"
    
    # Locators
    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BUTTON = (By.NAME, "btnK")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "div.g")
    SEARCH_RESULT_TITLES = (By.CSS_SELECTOR, "h3")
    SEARCH_RESULT_LINKS = (By.CSS_SELECTOR, "a[href]")
    SEARCH_RESULT_DESCRIPTIONS = (By.CSS_SELECTOR, ".VwiC3b")
    GOOGLE_LOGO = (By.ID, "hplogo")
    I_FEEL_LUCKY_BUTTON = (By.NAME, "btnI")
    SEARCH_TOOLS = (By.ID, "hdtb-tls")
    ABOUT_THIS_RESULT = (By.CSS_SELECTOR, "[data-ved]")
    NEXT_PAGE_BUTTON = (By.ID, "pnnext")
    PREVIOUS_PAGE_BUTTON = (By.ID, "pnprev")
    
    # Search suggestions
    SEARCH_SUGGESTIONS = (By.CSS_SELECTOR, ".wM6W7d span")
    SUGGESTION_DROPDOWN = (By.CSS_SELECTOR, ".aajZCb")
    
    # Language and region
    LANGUAGE_SETTINGS = (By.LINK_TEXT, "Settings")
    SEARCH_SETTINGS = (By.LINK_TEXT, "Search settings")
    
    def navigate_to_google(self) -> None:
        """Navigate to Google homepage."""
        logger.info("Navigating to Google homepage")
        self.navigate_to(self.URL)
        self.wait_for_page_load()
    
    def wait_for_page_load(self) -> None:
        """Wait for Google page to load completely."""
        logger.info("Waiting for Google page to load")
        self.wait_for_element_visible(self.SEARCH_BOX)
        logger.info("Google page loaded successfully")
    
    def search(self, query: str, press_enter: bool = True) -> None:
        """
        Perform search on Google.
        
        Args:
            query (str): Search query
            press_enter (bool): Whether to press Enter or click search button
        """
        logger.info(f"Searching for: {query}")
        
        # Clear and enter search query
        self.send_keys_to_element(self.SEARCH_BOX, query, clear_first=True)
        
        if press_enter:
            # Press Enter to search
            search_box = self.find_element(self.SEARCH_BOX)
            search_box.send_keys(Keys.RETURN)
        else:
            # Click search button
            self.click_element(self.SEARCH_BUTTON)
        
        # Wait for search results to load
        self.wait_for_search_results()
        logger.info(f"Search completed for: {query}")
    
    def wait_for_search_results(self) -> None:
        """Wait for search results to be visible."""
        logger.info("Waiting for search results to load")
        self.wait_for_element_visible(self.SEARCH_RESULTS)
        logger.info("Search results loaded")
    
    def get_search_results(self) -> List[WebElement]:
        """
        Get all search result elements.
        
        Returns:
            List[WebElement]: List of search result elements
        """
        logger.info("Getting search results")
        results = self.find_elements(self.SEARCH_RESULTS)
        logger.info(f"Found {len(results)} search results")
        return results
    
    def get_search_result_titles(self) -> List[str]:
        """
        Get titles of search results.
        
        Returns:
            List[str]: List of search result titles
        """
        logger.info("Getting search result titles")
        title_elements = self.find_elements(self.SEARCH_RESULT_TITLES)
        titles = [element.text for element in title_elements if element.text.strip()]
        logger.info(f"Found {len(titles)} search result titles")
        return titles
    
    def get_search_result_links(self) -> List[str]:
        """
        Get URLs of search results.
        
        Returns:
            List[str]: List of search result URLs
        """
        logger.info("Getting search result links")
        link_elements = self.find_elements(self.SEARCH_RESULT_LINKS)
        links = []
        
        for element in link_elements:
            href = element.get_attribute('href')
            if href and href.startswith('http'):
                links.append(href)
        
        logger.info(f"Found {len(links)} search result links")
        return links
    
    def click_search_result(self, index: int = 0) -> None:
        """
        Click on search result by index.
        
        Args:
            index (int): Index of search result to click (0-based)
        """
        logger.info(f"Clicking search result at index {index}")
        results = self.get_search_results()
        
        if index < len(results):
            result_link = results[index].find_element(By.CSS_SELECTOR, "a[href]")
            result_link.click()
            logger.info(f"Clicked search result at index {index}")
        else:
            logger.error(f"Search result index {index} out of range. Found {len(results)} results")
            raise IndexError(f"Search result index {index} out of range")
    
    def get_search_suggestions(self) -> List[str]:
        """
        Get search suggestions from dropdown.
        
        Returns:
            List[str]: List of search suggestions
        """
        logger.info("Getting search suggestions")
        try:
            suggestion_elements = self.find_elements(self.SEARCH_SUGGESTIONS)
            suggestions = [element.text for element in suggestion_elements if element.text.strip()]
            logger.info(f"Found {len(suggestions)} search suggestions")
            return suggestions
        except Exception as e:
            logger.warning(f"Could not get search suggestions: {str(e)}")
            return []
    
    def click_search_suggestion(self, suggestion_text: str) -> bool:
        """
        Click on search suggestion by text.
        
        Args:
            suggestion_text (str): Text of suggestion to click
            
        Returns:
            bool: True if suggestion was clicked
        """
        logger.info(f"Clicking search suggestion: {suggestion_text}")
        try:
            suggestions = self.find_elements(self.SEARCH_SUGGESTIONS)
            
            for suggestion in suggestions:
                if suggestion_text.lower() in suggestion.text.lower():
                    suggestion.click()
                    logger.info(f"Clicked search suggestion: {suggestion_text}")
                    return True
            
            logger.warning(f"Search suggestion not found: {suggestion_text}")
            return False
            
        except Exception as e:
            logger.error(f"Error clicking search suggestion: {str(e)}")
            return False
    
    def is_on_google_homepage(self) -> bool:
        """
        Check if currently on Google homepage.
        
        Returns:
            bool: True if on Google homepage
        """
        try:
            return (self.is_element_visible(self.SEARCH_BOX) and 
                   'google.com' in self.get_current_url().lower())
        except Exception:
            return False
    
    def is_on_search_results_page(self) -> bool:
        """
        Check if currently on Google search results page.
        
        Returns:
            bool: True if on search results page
        """
        try:
            return (self.is_element_visible(self.SEARCH_RESULTS) and 
                   '/search' in self.get_current_url())
        except Exception:
            return False
    
    def get_search_query_from_url(self) -> str:
        """
        Extract search query from current URL.
        
        Returns:
            str: Search query from URL
        """
        current_url = self.get_current_url()
        try:
            from urllib.parse import urlparse, parse_qs
            parsed_url = urlparse(current_url)
            query_params = parse_qs(parsed_url.query)
            return query_params.get('q', [''])[0]
        except Exception as e:
            logger.error(f"Error extracting search query from URL: {str(e)}")
            return ""
    
    def go_to_next_page(self) -> bool:
        """
        Navigate to next page of search results.
        
        Returns:
            bool: True if successfully navigated to next page
        """
        logger.info("Going to next page of search results")
        try:
            if self.is_element_present(self.NEXT_PAGE_BUTTON):
                self.click_element(self.NEXT_PAGE_BUTTON)
                self.wait_for_search_results()
                logger.info("Successfully navigated to next page")
                return True
            else:
                logger.warning("Next page button not found")
                return False
        except Exception as e:
            logger.error(f"Error navigating to next page: {str(e)}")
            return False
    
    def go_to_previous_page(self) -> bool:
        """
        Navigate to previous page of search results.
        
        Returns:
            bool: True if successfully navigated to previous page
        """
        logger.info("Going to previous page of search results")
        try:
            if self.is_element_present(self.PREVIOUS_PAGE_BUTTON):
                self.click_element(self.PREVIOUS_PAGE_BUTTON)
                self.wait_for_search_results()
                logger.info("Successfully navigated to previous page")
                return True
            else:
                logger.warning("Previous page button not found")
                return False
        except Exception as e:
            logger.error(f"Error navigating to previous page: {str(e)}")
            return False
    
    def clear_search_box(self) -> None:
        """Clear the search box."""
        logger.info("Clearing search box")
        search_box = self.find_element(self.SEARCH_BOX)
        search_box.clear()
    
    def get_search_box_value(self) -> str:
        """
        Get current value in search box.
        
        Returns:
            str: Current search box value
        """
        return self.get_element_attribute(self.SEARCH_BOX, "value")
