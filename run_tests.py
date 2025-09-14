#!/usr/bin/env python3
"""
Test runner script for the automation framework.
Provides convenient ways to run different test suites with various configurations.
"""

import sys
import os
import argparse
import subprocess
from datetime import datetime

# Add project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from utilities.logger import get_logger

logger = get_logger(__name__)


class TestRunner:
    """Test runner class with various execution options."""
    
    def __init__(self):
        self.project_root = project_root
        self.reports_dir = os.path.join(self.project_root, 'reports')
        self.ensure_directories()
    
    def ensure_directories(self):
        """Ensure required directories exist."""
        os.makedirs(self.reports_dir, exist_ok=True)
        os.makedirs(os.path.join(self.project_root, 'logs'), exist_ok=True)
        os.makedirs(os.path.join(self.project_root, 'screenshots'), exist_ok=True)
    
    def run_smoke_tests(self, browser='chrome', headless=False):
        """Run smoke tests."""
        logger.info("Running smoke tests")
        
        cmd = [
            sys.executable, '-m', 'pytest',
            '-m', 'smoke',
            '--browser', browser,
            '--html=reports/smoke_tests_report.html',
            '--self-contained-html',
            '-v'
        ]
        
        if headless:
            cmd.append('--headless')
        
        return self._execute_command(cmd)
    
    def run_regression_tests(self, browser='chrome', headless=False):
        """Run regression tests."""
        logger.info("Running regression tests")
        
        cmd = [
            sys.executable, '-m', 'pytest',
            '-m', 'regression',
            '--browser', browser,
            '--html=reports/regression_tests_report.html',
            '--self-contained-html',
            '-v'
        ]
        
        if headless:
            cmd.append('--headless')
        
        return self._execute_command(cmd)
    
    def run_all_tests(self, browser='chrome', headless=False, parallel=False):
        """Run all tests."""
        logger.info("Running all tests")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_name = f"all_tests_report_{timestamp}.html"
        
        cmd = [
            sys.executable, '-m', 'pytest',
            '--browser', browser,
            f'--html=reports/{report_name}',
            '--self-contained-html',
            '-v'
        ]
        
        if headless:
            cmd.append('--headless')
        
        if parallel:
            cmd.extend(['-n', 'auto'])
        
        return self._execute_command(cmd)
    
    def run_specific_test(self, test_path, browser='chrome', headless=False):
        """Run specific test file or test method."""
        logger.info(f"Running specific test: {test_path}")
        
        cmd = [
            sys.executable, '-m', 'pytest',
            test_path,
            '--browser', browser,
            '--html=reports/specific_test_report.html',
            '--self-contained-html',
            '-v', '-s'
        ]
        
        if headless:
            cmd.append('--headless')
        
        return self._execute_command(cmd)
    
    def run_tests_by_marker(self, marker, browser='chrome', headless=False):
        """Run tests by marker."""
        logger.info(f"Running tests with marker: {marker}")
        
        cmd = [
            sys.executable, '-m', 'pytest',
            '-m', marker,
            '--browser', browser,
            f'--html=reports/{marker}_tests_report.html',
            '--self-contained-html',
            '-v'
        ]
        
        if headless:
            cmd.append('--headless')
        
        return self._execute_command(cmd)
    
    def run_parallel_tests(self, browser='chrome', headless=False, workers=2):
        """Run tests in parallel."""
        logger.info(f"Running tests in parallel with {workers} workers")
        
        cmd = [
            sys.executable, '-m', 'pytest',
            '--browser', browser,
            '--html=reports/parallel_tests_report.html',
            '--self-contained-html',
            '-n', str(workers),
            '-v'
        ]
        
        if headless:
            cmd.append('--headless')
        
        return self._execute_command(cmd)
    
    def _execute_command(self, cmd):
        """Execute command and return result."""
        try:
            logger.info(f"Executing command: {' '.join(cmd)}")
            result = subprocess.run(cmd, cwd=self.project_root, capture_output=True, text=True)
            
            if result.stdout:
                logger.info(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                logger.error(f"STDERR:\n{result.stderr}")
            
            return result.returncode == 0
        
        except Exception as e:
            logger.error(f"Error executing command: {str(e)}")
            return False


def main():
    """Main function to parse arguments and run tests."""
    parser = argparse.ArgumentParser(description='Automation Framework Test Runner')
    
    # Test suite selection
    test_group = parser.add_mutually_exclusive_group(required=True)
    test_group.add_argument('--smoke', action='store_true', help='Run smoke tests')
    test_group.add_argument('--regression', action='store_true', help='Run regression tests')
    test_group.add_argument('--all', action='store_true', help='Run all tests')
    test_group.add_argument('--marker', type=str, help='Run tests by marker (e.g., search, ui, critical)')
    test_group.add_argument('--test', type=str, help='Run specific test file or method')
    
    # Browser options
    parser.add_argument('--browser', choices=['chrome', 'firefox', 'edge'], 
                       default='chrome', help='Browser to use (default: chrome)')
    parser.add_argument('--headless', action='store_true', 
                       help='Run in headless mode')
    
    # Execution options
    parser.add_argument('--parallel', action='store_true', 
                       help='Run tests in parallel')
    parser.add_argument('--workers', type=int, default=2, 
                       help='Number of parallel workers (default: 2)')
    
    args = parser.parse_args()
    
    # Create test runner
    runner = TestRunner()
    
    # Execute based on arguments
    success = False
    
    if args.smoke:
        success = runner.run_smoke_tests(args.browser, args.headless)
    elif args.regression:
        success = runner.run_regression_tests(args.browser, args.headless)
    elif args.all:
        success = runner.run_all_tests(args.browser, args.headless, args.parallel)
    elif args.marker:
        success = runner.run_tests_by_marker(args.marker, args.browser, args.headless)
    elif args.test:
        success = runner.run_specific_test(args.test, args.browser, args.headless)
    
    if args.parallel and not args.all:
        success = runner.run_parallel_tests(args.browser, args.headless, args.workers)
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
