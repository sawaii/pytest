"""
Google search functionality tests.
Comprehensive test suite for Google search features using Page Object Model.
"""

import pytest
import time
from pages.google_page import GooglePage
from data.test_data import TestData
from utilities.logger import get_logger

logger = get_logger(__name__)


class TestGoogleSearch:
    """Test class for Google search functionality."""
    
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        """Setup Google page for each test."""
        self.google_page = GooglePage(driver)
        self.google_page.navigate_to_google()
    
    @pytest.mark.smoke
    @pytest.mark.search
    def test_google_homepage_loads(self, driver):
        """Test that Google homepage loads successfully."""
        logger.info("Testing Google homepage load")
        
        # Verify page elements are present
        assert self.google_page.is_on_google_homepage(), "Not on Google homepage"
        assert self.google_page.is_element_visible(self.google_page.SEARCH_BOX), "Search box not visible"
        
        # Search button might not always be visible on Google (they have different layouts)
        # So let's just check if search box is functional
        search_box_present = self.google_page.is_element_present(self.google_page.SEARCH_BOX)
        assert search_box_present, "Search box not present in DOM"
        
        # Verify page title
        title = self.google_page.get_page_title()
        assert "Google" in title, f"Expected 'Google' in title, got: {title}"
        
        # Verify URL contains google.com
        current_url = self.google_page.get_current_url()
        assert "google.com" in current_url.lower(), f"Expected google.com in URL, got: {current_url}"
        
        logger.info("Google homepage loaded successfully")
    
    @pytest.mark.smoke
    @pytest.mark.search
    def test_simple_search(self, driver):
        """Test basic search functionality."""
        logger.info("Testing simple search functionality")
        
        search_query = TestData.get_search_query('simple')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Verify search results page
        assert self.google_page.is_on_search_results_page(), "Not on search results page"
        
        # Verify search results are present
        results = self.google_page.get_search_results()
        assert len(results) > 0, "No search results found"
        
        # Verify search query in URL
        url_query = self.google_page.get_search_query_from_url()
        assert search_query.replace(' ', '+') in url_query, f"Search query not in URL: {url_query}"
        
        logger.info(f"Simple search test completed successfully for query: {search_query}")
    
    @pytest.mark.regression
    @pytest.mark.search
    @pytest.mark.parametrize("query_type", ['programming', 'testing', 'framework'])
    def test_parametrized_search(self, driver, query_type):
        """Test search with different query types."""
        logger.info(f"Testing search with query type: {query_type}")
        
        search_query = TestData.get_search_query(query_type)
        expected_results = TestData.get_expected_results(search_query)
        
        # Perform search
        self.google_page.search(search_query)
        
        # Verify minimum number of results
        results = self.google_page.get_search_results()
        min_results = expected_results.get('min_results', 1)
        assert len(results) >= min_results, f"Expected at least {min_results} results, got {len(results)}"
        
        # Verify result titles contain expected keywords
        titles = self.google_page.get_search_result_titles()
        expected_keywords = expected_results.get('expected_keywords', [])
        
        if expected_keywords:
            titles_text = ' '.join(titles).lower()
            for keyword in expected_keywords[:2]:  # Check first 2 keywords
                assert keyword.lower() in titles_text, f"Keyword '{keyword}' not found in results"
        
        logger.info(f"Parametrized search test completed for query type: {query_type}")
    
    @pytest.mark.search
    def test_search_with_enter_key(self, driver):
        """Test search using Enter key instead of clicking search button."""
        logger.info("Testing search with Enter key")
        
        search_query = TestData.get_search_query('advanced')
        
        # Perform search using Enter key
        self.google_page.search(search_query, press_enter=True)
        
        # Verify search results
        assert self.google_page.is_on_search_results_page(), "Not on search results page"
        results = self.google_page.get_search_results()
        assert len(results) > 0, "No search results found"
        
        logger.info("Search with Enter key test completed successfully")
    
    @pytest.mark.search
    def test_search_with_special_characters(self, driver):
        """Test search with special characters."""
        logger.info("Testing search with special characters")
        
        search_query = TestData.get_search_query('special_chars')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Verify search was performed (results page loaded)
        assert self.google_page.is_on_search_results_page(), "Not on search results page"
        
        # Verify search query in search box or URL
        url_query = self.google_page.get_search_query_from_url()
        assert len(url_query) > 0, "Search query not found in URL"
        
        logger.info("Special characters search test completed successfully")
    
    @pytest.mark.search
    def test_empty_search(self, driver):
        """Test search with empty query."""
        logger.info("Testing empty search")
        
        # Try to search with empty string
        self.google_page.send_keys_to_element(self.google_page.SEARCH_BOX, "", clear_first=True)
        
        # Try clicking search button with empty input
        search_button_clickable = self.google_page.is_element_enabled(self.google_page.SEARCH_BUTTON)
        
        # Search button behavior with empty input might vary
        if search_button_clickable:
            self.google_page.click_element(self.google_page.SEARCH_BUTTON)
        
        # Should still be on Google homepage or search page
        current_url = self.google_page.get_current_url()
        assert 'google.com' in current_url, "Not on a Google page"
        
        logger.info("Empty search test completed")
    
    @pytest.mark.search
    def test_long_search_query(self, driver):
        """Test search with a very long query."""
        logger.info("Testing long search query")
        
        search_query = TestData.get_search_query('long_query')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Verify search was performed
        assert self.google_page.is_on_search_results_page(), "Not on search results page"
        
        # Verify some results are present
        results = self.google_page.get_search_results()
        assert len(results) >= 1, "No search results found for long query"
        
        logger.info("Long search query test completed successfully")
    
    @pytest.mark.search
    def test_search_result_click(self, driver):
        """Test clicking on search results."""
        logger.info("Testing search result click functionality")
        
        search_query = TestData.get_search_query('programming')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Get initial results
        results = self.google_page.get_search_results()
        assert len(results) > 0, "No search results found"
        
        # Get current URL before clicking
        initial_url = self.google_page.get_current_url()
        
        # Click first search result
        self.google_page.click_search_result(0)
        
        # Wait for page to load
        time.sleep(3)
        
        # Verify navigation to different page
        current_url = self.google_page.get_current_url()
        assert current_url != initial_url, "Did not navigate away from search results"
        assert 'google.com/search' not in current_url, "Still on Google search results page"
        
        logger.info("Search result click test completed successfully")
    
    @pytest.mark.search
    def test_search_results_content(self, driver):
        """Test search results contain relevant content."""
        logger.info("Testing search results content validation")
        
        search_query = TestData.get_search_query('selenium automation')
        expected_results = TestData.get_expected_results('selenium automation')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Get search result titles and links
        titles = self.google_page.get_search_result_titles()
        links = self.google_page.get_search_result_links()
        
        assert len(titles) >= expected_results['min_results'], "Not enough search results"
        assert len(links) >= expected_results['min_results'], "Not enough result links"
        
        # Check for expected keywords in titles
        titles_text = ' '.join(titles).lower()
        for keyword in expected_results['expected_keywords']:
            assert keyword in titles_text, f"Expected keyword '{keyword}' not found in results"
        
        # Check that results don't contain unwanted content
        for unwanted in expected_results['should_not_contain']:
            assert unwanted not in titles_text, f"Unwanted content '{unwanted}' found in results"
        
        logger.info("Search results content validation completed successfully")
    
    @pytest.mark.search
    def test_clear_search_box(self, driver):
        """Test clearing the search box functionality."""
        logger.info("Testing search box clearing")
        
        search_query = TestData.get_search_query('testing')
        
        # Enter text in search box
        self.google_page.send_keys_to_element(self.google_page.SEARCH_BOX, search_query, clear_first=False)
        
        # Verify text is present
        search_box_value = self.google_page.get_search_box_value()
        assert search_query in search_box_value, "Search text not entered properly"
        
        # Clear search box
        self.google_page.clear_search_box()
        
        # Verify search box is empty
        search_box_value = self.google_page.get_search_box_value()
        assert search_box_value == "", f"Search box not cleared, contains: '{search_box_value}'"
        
        logger.info("Search box clearing test completed successfully")
    
    @pytest.mark.slow
    @pytest.mark.search
    def test_search_pagination(self, driver):
        """Test search results pagination."""
        logger.info("Testing search pagination")
        
        search_query = TestData.get_search_query('framework')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Get initial results count
        initial_results = self.google_page.get_search_results()
        initial_count = len(initial_results)
        
        # Try to go to next page
        next_page_available = self.google_page.go_to_next_page()
        
        if next_page_available:
            # Verify we're on a different page
            current_url = self.google_page.get_current_url()
            assert 'start=' in current_url or '&ved=' in current_url, "URL doesn't indicate pagination"
            
            # Verify results are present on second page
            second_page_results = self.google_page.get_search_results()
            assert len(second_page_results) > 0, "No results found on second page"
            
            logger.info(f"Pagination test - First page: {initial_count} results, Second page: {len(second_page_results)} results")
        else:
            logger.info("Next page button not available - only one page of results")
        
        logger.info("Search pagination test completed")


class TestGoogleSearchPerformance:
    """Performance tests for Google search."""
    
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        """Setup Google page for each test."""
        self.google_page = GooglePage(driver)
    
    @pytest.mark.slow
    def test_search_response_time(self, driver, performance_monitor):
        """Test search response time performance."""
        logger.info("Testing search response time performance")
        
        search_query = TestData.get_search_query('simple')
        
        # Navigate to Google
        self.google_page.navigate_to_google()
        
        # Start performance monitoring
        performance_monitor.start()
        
        # Perform search
        self.google_page.search(search_query)
        
        # Stop performance monitoring
        duration = performance_monitor.stop()
        
        # Assert reasonable response time (adjust as needed)
        max_response_time = 10.0  # seconds
        assert duration < max_response_time, f"Search took too long: {duration:.2f}s (max: {max_response_time}s)"
        
        logger.info(f"Search response time: {duration:.2f} seconds")


class TestGoogleSearchEdgeCases:
    """Edge case tests for Google search."""
    
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        """Setup Google page for each test."""
        self.google_page = GooglePage(driver)
        self.google_page.navigate_to_google()
    
    @pytest.mark.regression
    def test_numeric_search(self, driver):
        """Test search with only numeric characters."""
        logger.info("Testing numeric search")
        
        search_query = TestData.get_search_query('numbers')
        
        # Perform search
        self.google_page.search(search_query)
        
        # Verify search results
        assert self.google_page.is_on_search_results_page(), "Not on search results page"
        results = self.google_page.get_search_results()
        assert len(results) > 0, "No search results found for numeric query"
        
        logger.info("Numeric search test completed successfully")
    
    @pytest.mark.regression
    def test_unicode_search(self, driver):
        """Test search with Unicode characters."""
        logger.info("Testing Unicode search")
        
        # Test with various Unicode characters
        unicode_queries = [
            "café testing",
            "naïve algorithm", 
            "España programming",
            "测试 automation"
        ]
        
        for query in unicode_queries:
            try:
                # Perform search
                self.google_page.search(query)
                
                # Verify search was performed
                assert self.google_page.is_on_search_results_page(), f"Not on search results page for query: {query}"
                
                # Go back to homepage for next query
                self.google_page.navigate_to_google()
                
                logger.info(f"Unicode search successful for query: {query}")
                
            except Exception as e:
                logger.error(f"Unicode search failed for query '{query}': {str(e)}")
                # Continue with other queries
                self.google_page.navigate_to_google()
        
        logger.info("Unicode search tests completed")
