package com.example.tests;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.junit.Test;
import org.junit.After;
import org.junit.Before;

public class LoginTest {
    
    private WebDriver driver;
    private WebDriverWait wait;
    
    @Before
    public void setUp() {
        driver = new ChromeDriver();
        wait = new WebDriverWait(driver, 10);
    }
    
    @Test
    public void testLogin() {
        driver.get("https://example.com/login");
        
        WebElement usernameField = driver.findElement(By.id("username"));
        usernameField.sendKeys("testuser");
        
        WebElement passwordField = driver.findElement(By.id("password"));
        passwordField.sendKeys("testpass");
        
        WebElement loginButton = driver.findElement(By.className("login-btn"));
        loginButton.click();
        
        wait.until(ExpectedConditions.elementToBeClickable(By.id("dashboard")));
        
        WebElement welcomeMessage = driver.findElement(By.xpath("//h1[@class='welcome']"));
        String messageText = welcomeMessage.getText();
        
        assert messageText.contains("Welcome");
    }
    
    @Test
    public void testLogout() {
        driver.get("https://example.com/dashboard");
        
        driver.findElement(By.linkText("Logout")).click();
        
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("login-form")));
    }
    
    @After
    public void tearDown() {
        driver.quit();
    }
}

