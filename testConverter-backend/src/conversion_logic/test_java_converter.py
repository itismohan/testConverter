import unittest
import tempfile
import os
from .java_converter import JavaConverter

class TestJavaConverter(unittest.TestCase):
    
    def setUp(self):
        self.converter = JavaConverter()
    
    def test_simple_navigation(self):
        """Test basic navigation conversion"""
        java_code = 'driver.get("https://example.com");'
        result = self.converter.convert_code(java_code)
        self.assertIn('await page.goto("https://example.com");', result)
    
    def test_element_click(self):
        """Test element click conversion"""
        java_code = 'driver.findElement(By.id("button")).click();'
        result = self.converter.convert_code(java_code)
        self.assertIn('await page.locator("#button").click();', result)
    
    def test_element_send_keys(self):
        """Test element text input conversion"""
        java_code = 'driver.findElement(By.id("input")).sendKeys("test");'
        result = self.converter.convert_code(java_code)
        self.assertIn('await page.locator("#input").fill("test");', result)
    
    def test_variable_declaration(self):
        """Test WebElement variable declaration"""
        java_code = 'WebElement element = driver.findElement(By.id("test"));'
        result = self.converter.convert_code(java_code)
        self.assertIn('const element = page.locator("#test");', result)
    
    def test_variable_action(self):
        """Test action on WebElement variable"""
        java_code = '''
        WebElement element = driver.findElement(By.id("test"));
        element.click();
        '''
        result = self.converter.convert_code(java_code)
        self.assertIn('const element = page.locator("#test");', result)
        self.assertIn('await element.click();', result)
    
    def test_wait_condition(self):
        """Test WebDriverWait conversion"""
        java_code = 'wait.until(ExpectedConditions.elementToBeClickable(By.id("button")));'
        result = self.converter.convert_code(java_code)
        self.assertIn('await page.locator("#button").waitFor({ state: "visible" });', result)
    
    def test_different_locators(self):
        """Test different locator strategies"""
        test_cases = [
            ('By.id("test")', '#test'),
            ('By.className("btn")', '.btn'),
            ('By.xpath("//div")', 'xpath=//div'),
            ('By.cssSelector(".class")', '.class'),
            ('By.linkText("Click")', 'text="Click"'),
        ]
        
        for by_locator, expected_locator in test_cases:
            java_code = f'driver.findElement({by_locator}).click();'
            result = self.converter.convert_code(java_code)
            self.assertIn(f'await page.locator("{expected_locator}").click();', result)
    
    def test_file_conversion(self):
        """Test file-based conversion"""
        java_code = '''
        public class TestClass {
            @Test
            public void testMethod() {
                driver.get("https://example.com");
                driver.findElement(By.id("button")).click();
            }
        }
        '''
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.java', delete=False) as f:
            f.write(java_code)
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
        self.assertIn('WebDriver initialization (ChromeDriver, FirefoxDriver, etc.)', patterns)

if __name__ == '__main__':
    unittest.main()

