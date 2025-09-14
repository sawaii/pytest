"""
Configuration settings for the automation framework.
This module contains all the configuration parameters used across the framework.
"""

import os
from typing import Dict, Any


class Config:
    """Configuration class containing all framework settings."""
    
    # Browser Configuration
    BROWSER = os.getenv('BROWSER', 'chrome').lower()
    HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', '10'))
    EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', '15'))
    PAGE_LOAD_TIMEOUT = int(os.getenv('PAGE_LOAD_TIMEOUT', '30'))
    WINDOW_SIZE = os.getenv('WINDOW_SIZE', '1920,1080')
    
    # Environment URLs
    BASE_URL = os.getenv('BASE_URL', 'https://www.google.com')
    STAGING_URL = os.getenv('STAGING_URL', 'https://staging.example.com')
    PROD_URL = os.getenv('PROD_URL', 'https://www.example.com')
    
    # Test Configuration
    SCREENSHOT_ON_FAILURE = os.getenv('SCREENSHOT_ON_FAILURE', 'true').lower() == 'true'
    PARALLEL_WORKERS = int(os.getenv('PARALLEL_WORKERS', '2'))
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO').upper()
    
    # Directory Paths
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    SCREENSHOTS_DIR = os.path.join(PROJECT_ROOT, 'screenshots')
    REPORTS_DIR = os.path.join(PROJECT_ROOT, 'reports')
    DRIVERS_DIR = os.path.join(PROJECT_ROOT, 'drivers')
    DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
    
    # Test Data
    TEST_USERNAME = os.getenv('TEST_USERNAME', 'testuser@example.com')
    TEST_PASSWORD = os.getenv('TEST_PASSWORD', 'testpassword123')
    
    # Chrome Options
    CHROME_OPTIONS = [
        '--no-sandbox',
        '--disable-dev-shm-usage',
        '--disable-gpu',
        '--disable-extensions',
        '--disable-infobars',
        '--disable-notifications',
        '--disable-popup-blocking',
        '--start-maximized'
    ]
    
    # Firefox Options  
    FIREFOX_OPTIONS = [
        '--no-sandbox',
        '--disable-dev-shm-usage'
    ]
    
    @classmethod
    def get_browser_options(cls, browser: str = None) -> list:
        """
        Get browser-specific options.
        
        Args:
            browser (str): Browser name (chrome, firefox, edge)
            
        Returns:
            list: Browser options
        """
        browser = browser or cls.BROWSER
        
        if browser.lower() == 'chrome':
            return cls.CHROME_OPTIONS
        elif browser.lower() == 'firefox':
            return cls.FIREFOX_OPTIONS
        else:
            return []
    
    @classmethod
    def get_all_config(cls) -> Dict[str, Any]:
        """
        Get all configuration as a dictionary.
        
        Returns:
            Dict[str, Any]: All configuration values
        """
        return {
            'browser': cls.BROWSER,
            'headless': cls.HEADLESS,
            'implicit_wait': cls.IMPLICIT_WAIT,
            'explicit_wait': cls.EXPLICIT_WAIT,
            'page_load_timeout': cls.PAGE_LOAD_TIMEOUT,
            'base_url': cls.BASE_URL,
            'screenshot_on_failure': cls.SCREENSHOT_ON_FAILURE,
            'parallel_workers': cls.PARALLEL_WORKERS,
            'log_level': cls.LOG_LEVEL
        }
