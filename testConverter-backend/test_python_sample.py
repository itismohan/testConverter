from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class LoginTest(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)
    
    def test_login(self):
        self.driver.get("https://example.com/login")
        
        username_field = self.driver.find_element(By.ID, "username")
        username_field.send_keys("testuser")
        
        password_field = self.driver.find_element(By.ID, "password")
        password_field.send_keys("testpass")
        
        login_button = self.driver.find_element(By.CLASS_NAME, "login-btn")
        login_button.click()
        
        self.wait.until(EC.element_to_be_clickable((By.ID, "dashboard")))
        
        welcome_message = self.driver.find_element(By.XPATH, "//h1[@class='welcome']")
        message_text = welcome_message.text
        
        assert "Welcome" in self.driver.page_source
    
    def test_logout(self):
        self.driver.get("https://example.com/dashboard")
        
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        
        self.wait.until(EC.visibility_of_element_located((By.ID, "login-form")))
    
    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()

