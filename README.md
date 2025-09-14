# Python Selenium Automation Framework

A comprehensive, robust Python automation framework built with Selenium WebDriver and pytest for web application testing.

## 🏗️ Framework Architecture

This framework follows industry best practices and includes:

- **Page Object Model (POM)** - Maintainable and reusable page objects
- **Data-Driven Testing** - External test data management
- **Parallel Execution** - Faster test execution with pytest-xdist
- **Cross-Browser Support** - Chrome, Firefox, Edge support
- **Comprehensive Reporting** - HTML reports with pytest-html
- **Screenshot Capture** - Automatic screenshots on failures
- **Logging System** - Detailed logging with multiple levels
- **Configuration Management** - Centralized configuration
- **Wait Strategies** - Robust explicit wait implementations

## 📁 Project Structure

```
pytest/
├── config/                 # Configuration files
│   ├── __init__.py
│   └── config.py          # Framework configuration
├── data/                   # Test data
│   ├── __init__.py
│   └── test_data.py       # Test data classes
├── pages/                  # Page Object Model
│   ├── __init__.py
│   ├── base_page.py       # Base page class
│   └── google_page.py     # Google page implementation
├── tests/                  # Test cases
│   ├── __init__.py
│   ├── conftest.py        # Pytest fixtures and configuration
│   ├── test_google_search.py    # Google search tests
│   └── test_browser_functionality.py  # Browser functionality tests
├── utilities/              # Utility modules
│   ├── __init__.py
│   ├── driver_factory.py  # WebDriver factory
│   ├── logger.py          # Logging utility
│   ├── screenshot_helper.py  # Screenshot utilities
│   └── wait_helper.py     # Wait strategies
├── reports/               # Test reports (generated)
├── screenshots/           # Screenshots (generated)
├── logs/                  # Log files (generated)
├── drivers/               # WebDriver binaries (managed by WebDriverManager)
├── requirements.txt       # Python dependencies
├── pytest.ini           # Pytest configuration
├── run_tests.py          # Test runner script
└── README.md             # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Chrome browser (latest stable version)
- Git (optional)

### Installation

1. **Clone or download the project:**
   ```bash
   git clone <repository-url>
   cd pytest
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run smoke tests:**
   ```bash
   python run_tests.py --smoke
   ```

## 🧪 Running Tests

### Using the Test Runner Script

The framework includes a convenient test runner script (`run_tests.py`) with multiple options:

```bash
# Run smoke tests
python run_tests.py --smoke

# Run regression tests
python run_tests.py --regression

# Run all tests
python run_tests.py --all

# Run tests with specific marker
python run_tests.py --marker search

# Run specific test file
python run_tests.py --test tests/test_google_search.py

# Run in headless mode
python run_tests.py --smoke --headless

# Run with different browser
python run_tests.py --smoke --browser firefox

# Run in parallel
python run_tests.py --all --parallel --workers 4
```

### Using pytest Directly

```bash
# Run all tests
pytest

# Run smoke tests only
pytest -m smoke

# Run with specific browser
pytest --browser chrome

# Run in headless mode
pytest --headless

# Run in parallel
pytest -n auto

# Run with verbose output
pytest -v -s

# Run specific test file
pytest tests/test_google_search.py

# Run specific test method
pytest tests/test_google_search.py::TestGoogleSearch::test_simple_search
```

## 📊 Test Markers

The framework uses pytest markers to categorize tests:

- `@pytest.mark.smoke` - Critical functionality tests
- `@pytest.mark.regression` - Full regression test suite
- `@pytest.mark.critical` - Business-critical tests
- `@pytest.mark.search` - Search functionality tests
- `@pytest.mark.ui` - User interface tests
- `@pytest.mark.slow` - Long-running tests

## 🔧 Configuration

### Environment Variables

You can override default settings using environment variables:

```bash
export BROWSER=firefox
export HEADLESS=true
export BASE_URL=https://staging.example.com
export IMPLICIT_WAIT=15
export EXPLICIT_WAIT=20
```

### Configuration File

Modify `config/config.py` to change framework defaults:

```python
class Config:
    BROWSER = 'chrome'
    HEADLESS = False
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15
    BASE_URL = 'https://www.google.com'
    # ... other configurations
```

## 📸 Screenshots and Reporting

### Screenshots

- Automatic screenshots on test failures (configurable)
- Manual screenshot capture available in tests
- Screenshots saved in `screenshots/` directory
- Timestamped filenames for easy identification

### Reports

- HTML reports generated in `reports/` directory
- Detailed test execution information
- Screenshots embedded in failure reports
- Test duration and statistics

### Logging

- Multiple log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- Console and file logging
- Separate error log files
- Timestamped log entries

## 🔄 Cross-Browser Testing

The framework supports multiple browsers:

```bash
# Chrome (default)
python run_tests.py --smoke --browser chrome

# Firefox
python run_tests.py --smoke --browser firefox

# Edge
python run_tests.py --smoke --browser edge

# Headless mode (any browser)
python run_tests.py --smoke --browser chrome --headless
```

## 🏃‍♂️ Parallel Execution

Run tests faster with parallel execution:

```bash
# Auto-detect CPU cores
pytest -n auto

# Specify number of workers
pytest -n 4

# Using test runner
python run_tests.py --all --parallel --workers 4
```

## 📝 Writing New Tests

### Creating a New Page Object

1. Create a new file in `pages/` directory:

```python
# pages/example_page.py
from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ExamplePage(BasePage):
    # Locators
    EXAMPLE_BUTTON = (By.ID, "example-button")
    
    def click_example_button(self):
        self.click_element(self.EXAMPLE_BUTTON)
```

### Creating a New Test

1. Create a new test file in `tests/` directory:

```python
# tests/test_example.py
import pytest
from pages.example_page import ExamplePage

class TestExample:
    @pytest.fixture(autouse=True)
    def setup_page(self, driver):
        self.example_page = ExamplePage(driver)
    
    @pytest.mark.smoke
    def test_example_functionality(self, driver):
        self.example_page.navigate_to("https://example.com")
        self.example_page.click_example_button()
        # Add assertions
```

## 🛠️ Utilities

### Driver Factory

Centralized WebDriver management with automatic driver downloads:

```python
from utilities.driver_factory import get_driver
driver = get_driver('chrome', headless=False)
```

### Wait Helper

Robust wait strategies:

```python
from utilities.wait_helper import WaitHelper
wait_helper = WaitHelper(driver)
element = wait_helper.wait_for_element_clickable(locator)
```

### Screenshot Helper

Easy screenshot capture:

```python
from utilities.screenshot_helper import ScreenshotHelper
screenshot_helper = ScreenshotHelper(driver)
screenshot_helper.take_screenshot("test_failure")
```

## 🐛 Debugging

### Common Issues

1. **ChromeDriver not found**: WebDriverManager automatically downloads drivers
2. **Element not found**: Check locators and wait conditions
3. **Tests failing intermittently**: Review wait strategies and timing
4. **Permission errors**: Ensure proper file/directory permissions

### Debug Mode

Run tests with debug output:

```bash
pytest -v -s --log-cli-level=DEBUG
```

## 📈 Best Practices

1. **Use Page Object Model** - Keep locators and page methods in page objects
2. **Implement Proper Waits** - Use explicit waits instead of sleep
3. **Data-Driven Testing** - Externalize test data from test logic
4. **Independent Tests** - Each test should be independent and isolated
5. **Meaningful Assertions** - Use descriptive assertion messages
6. **Test Organization** - Use appropriate markers and test structure
7. **Error Handling** - Implement proper error handling and logging

## 📋 Test Data Management

Test data is managed through the `TestData` class:

```python
from data.test_data import TestData

# Get search queries
query = TestData.get_search_query('programming')

# Get user data
user = TestData.get_test_user('valid_user')
```

## 🔐 Security Considerations

- Never commit sensitive data (passwords, API keys) to version control
- Use environment variables for sensitive configuration
- Implement proper data masking in logs
- Regular dependency updates for security patches

## 🤝 Contributing

1. Follow the existing code structure and patterns
2. Add appropriate tests for new features
3. Update documentation for significant changes
4. Use meaningful commit messages
5. Follow Python PEP 8 style guidelines

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For questions and support:
- Check the documentation above
- Review the code examples
- Check the logs for detailed error information
- Create an issue for bugs or feature requests

---

Happy Testing! 🎉
