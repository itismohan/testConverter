import unittest
import tempfile
import os
from .python_converter import PythonConverter

class TestPythonConverter(unittest.TestCase):
    
    def setUp(self):
        self.converter = PythonConverter()
    
    def test_simple_navigation(self):
        """Test basic navigation conversion"""
        python_code = 'driver.get("https://example.com")'
        result = self.converter.convert_code(python_code)
        self.assertIn('await page.goto("https://example.com");', result)
    
    def test_element_click(self):
        """Test element click conversion"""
        python_code = 'driver.find_element(By.ID, "button").click()'
        result = self.converter.convert_code(python_code)
        self.assertIn('await page.locator("#button").click();', result)
    
    def test_element_send_keys(self):
        """Test element text input conversion"""
        python_code = 'driver.find_element(By.ID, "input").send_keys("test")'
        result = self.converter.convert_code(python_code)
        self.assertIn('await page.locator("#input").fill("test");', result)
    
    def test_variable_declaration(self):
        """Test element variable declaration"""
        python_code = 'element = driver.find_element(By.ID, "test")'
        result = self.converter.convert_code(python_code)
        self.assertIn('element = page.locator("#test");', result)
    
    def test_variable_action(self):
        """Test action on element variable"""
        python_code = '''
        element = driver.find_element(By.ID, "test")
        element.click()
        '''
        result = self.converter.convert_code(python_code)
        self.assertIn('element = page.locator("#test");', result)
        self.assertIn('await element.click();', result)
    
    def test_wait_condition(self):
        """Test WebDriverWait conversion"""
        python_code = 'wait.until(EC.element_to_be_clickable((By.ID, "button")))'
        result = self.converter.convert_code(python_code)
        self.assertIn('await page.locator("#button").waitFor({ state: "visible" });', result)
    
    def test_different_locators(self):
        """Test different locator strategies"""
        test_cases = [
            ('By.ID, "test"', '#test'),
            ('By.CLASS_NAME, "btn"', '.btn'),
            ('By.XPATH, "//div"', 'xpath=//div'),
            ('By.CSS_SELECTOR, ".class"', '.class'),
            ('By.LINK_TEXT, "Click"', 'text="Click"'),
        ]
        
        for by_locator, expected_locator in test_cases:
            python_code = f'driver.find_element({by_locator}).click()'
            result = self.converter.convert_code(python_code)
            self.assertIn(f'await page.locator("{expected_locator}").click();', result)
    
    def test_assertion_conversion(self):
        """Test assertion conversion"""
        python_code = 'assert "Welcome" in driver.page_source'
        result = self.converter.convert_code(python_code)
        self.assertIn('await expect(page).toContainText("Welcome");', result)
    
    def test_file_conversion(self):
        """Test file-based conversion"""
        python_code = '''
        class TestClass:
            def test_method(self):
                driver.get("https://example.com")
                driver.find_element(By.ID, "button").click()
        '''
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(python_code)
            temp_file = f.name
        
        try:
            result = self.converter.convert_file(temp_file)
            self.assertIn('test.describe', result)
            self.assertIn('test(', result)
            self.assertIn('await page.goto', result)
            self.assertIn('await page.locator', result)
        finally:
            os.unlink(temp_file)
    
    def test_supported_patterns(self):
        """Test that supported patterns are returned"""
        patterns = self.converter.get_supported_patterns()
        self.assertIsInstance(patterns, list)
        self.assertGreater(len(patterns), 0)
        self.assertIn('WebDriver initialization (webdriver.Chrome, webdriver.Firefox, etc.)', patterns)

if __name__ == '__main__':
    unittest.main()

