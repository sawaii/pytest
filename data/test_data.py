"""
Test data for automation tests.
Contains test data used across different test scenarios.
"""

from typing import Dict, List, Any


class TestData:
    """Test data class containing various test scenarios data."""
    
    # Search queries for Google tests
    SEARCH_QUERIES = {
        'simple': 'selenium automation',
        'programming': 'python programming',
        'testing': 'software testing best practices',
        'framework': 'test automation framework',
        'advanced': 'selenium webdriver python tutorial',
        'special_chars': 'testing with @#$%^&*()',
        'numbers': '12345 test data',
        'long_query': 'this is a very long search query to test the search functionality with extended text input'
    }
    
    # Expected results for validation
    EXPECTED_SEARCH_RESULTS = {
        'selenium automation': {
            'min_results': 5,
            'expected_keywords': ['selenium', 'automation', 'testing', 'webdriver'],
            'should_not_contain': ['error', '404', 'not found']
        },
        'python programming': {
            'min_results': 5,
            'expected_keywords': ['python', 'programming', 'code', 'tutorial'],
            'should_not_contain': ['error', '404', 'not found']
        }
    }
    
    # Browser configurations
    BROWSER_CONFIGS = {
        'chrome': {
            'browser': 'chrome',
            'headless': False,
            'window_size': '1920,1080'
        },
        'chrome_headless': {
            'browser': 'chrome',
            'headless': True,
            'window_size': '1920,1080'
        },
        'firefox': {
            'browser': 'firefox',
            'headless': False,
            'window_size': '1920,1080'
        },
        'firefox_headless': {
            'browser': 'firefox',
            'headless': True,
            'window_size': '1920,1080'
        }
    }
    
    # Test URLs
    URLS = {
        'google': 'https://www.google.com',
        'google_search': 'https://www.google.com/search?q=',
        'github': 'https://github.com',
        'stackoverflow': 'https://stackoverflow.com',
        'selenium_docs': 'https://selenium-python.readthedocs.io/'
    }
    
    # User credentials (for demo purposes - use secure storage in real projects)
    TEST_USERS = {
        'valid_user': {
            'username': 'testuser@example.com',
            'password': 'Test123!@#',
            'first_name': 'Test',
            'last_name': 'User'
        },
        'invalid_user': {
            'username': 'invalid@example.com',
            'password': 'wrongpassword',
            'first_name': 'Invalid',
            'last_name': 'User'
        }
    }
    
    # Form test data
    FORM_DATA = {
        'contact_form': {
            'name': 'John Doe',
            'email': 'john.doe@example.com',
            'phone': '+1234567890',
            'message': 'This is a test message for automation testing.',
            'subject': 'Test Automation Inquiry'
        },
        'registration_form': {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'jane.smith@example.com',
            'password': 'SecurePass123!',
            'confirm_password': 'SecurePass123!',
            'date_of_birth': '01/15/1990',
            'phone': '+1987654321'
        }
    }
    
    # API test data
    API_DATA = {
        'endpoints': {
            'users': '/api/v1/users',
            'posts': '/api/v1/posts',
            'comments': '/api/v1/comments'
        },
        'headers': {
            'content_type': 'application/json',
            'accept': 'application/json',
            'user_agent': 'Test-Automation-Framework/1.0'
        },
        'status_codes': {
            'success': 200,
            'created': 201,
            'no_content': 204,
            'bad_request': 400,
            'unauthorized': 401,
            'forbidden': 403,
            'not_found': 404,
            'internal_server_error': 500
        }
    }
    
    # File upload test data
    FILE_DATA = {
        'valid_files': [
            'test_image.jpg',
            'test_document.pdf',
            'test_data.csv'
        ],
        'invalid_files': [
            'malicious.exe',
            'oversized_file.zip'
        ],
        'file_types': {
            'images': ['.jpg', '.png', '.gif', '.bmp'],
            'documents': ['.pdf', '.doc', '.docx', '.txt'],
            'spreadsheets': ['.xls', '.xlsx', '.csv']
        }
    }
    
    # Database test data
    DATABASE_DATA = {
        'test_users': [
            {
                'id': 1,
                'username': 'user1',
                'email': 'user1@test.com',
                'status': 'active'
            },
            {
                'id': 2,
                'username': 'user2',
                'email': 'user2@test.com',
                'status': 'inactive'
            }
        ],
        'test_products': [
            {
                'id': 1,
                'name': 'Test Product 1',
                'price': 29.99,
                'category': 'electronics'
            },
            {
                'id': 2,
                'name': 'Test Product 2',
                'price': 49.99,
                'category': 'books'
            }
        ]
    }
    
    # Performance test data
    PERFORMANCE_DATA = {
        'load_test': {
            'concurrent_users': 10,
            'test_duration': 60,  # seconds
            'ramp_up_time': 30    # seconds
        },
        'stress_test': {
            'concurrent_users': 100,
            'test_duration': 300,  # seconds
            'ramp_up_time': 60     # seconds
        },
        'acceptable_response_times': {
            'page_load': 3000,     # milliseconds
            'api_response': 500,   # milliseconds
            'database_query': 100  # milliseconds
        }
    }
    
    @classmethod
    def get_search_query(cls, query_type: str) -> str:
        """
        Get search query by type.
        
        Args:
            query_type (str): Type of search query
            
        Returns:
            str: Search query
        """
        return cls.SEARCH_QUERIES.get(query_type, cls.SEARCH_QUERIES['simple'])
    
    @classmethod
    def get_expected_results(cls, query: str) -> Dict[str, Any]:
        """
        Get expected results for search query.
        
        Args:
            query (str): Search query
            
        Returns:
            Dict[str, Any]: Expected results configuration
        """
        return cls.EXPECTED_SEARCH_RESULTS.get(query, {
            'min_results': 1,
            'expected_keywords': [],
            'should_not_contain': []
        })
    
    @classmethod
    def get_browser_config(cls, config_name: str) -> Dict[str, Any]:
        """
        Get browser configuration by name.
        
        Args:
            config_name (str): Configuration name
            
        Returns:
            Dict[str, Any]: Browser configuration
        """
        return cls.BROWSER_CONFIGS.get(config_name, cls.BROWSER_CONFIGS['chrome'])
    
    @classmethod
    def get_test_user(cls, user_type: str) -> Dict[str, str]:
        """
        Get test user data by type.
        
        Args:
            user_type (str): Type of test user
            
        Returns:
            Dict[str, str]: User data
        """
        return cls.TEST_USERS.get(user_type, cls.TEST_USERS['valid_user'])
    
    @classmethod
    def get_form_data(cls, form_type: str) -> Dict[str, str]:
        """
        Get form test data by type.
        
        Args:
            form_type (str): Type of form
            
        Returns:
            Dict[str, str]: Form data
        """
        return cls.FORM_DATA.get(form_type, {})
