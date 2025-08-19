import javalang
import re
import os
from typing import Dict, List, Optional, Tuple

class EnhancedJavaConverter:
    """Enhanced Selenium Java to Playwright TypeScript converter using AST parsing"""
    
    def __init__(self):
        # Selenium to Playwright method mappings
        self.method_mappings = {
            # WebDriver methods
            'get': 'goto',
            'navigate().to': 'goto',
            'quit': 'close',
            'close': 'close',
            
            # Element interaction methods
            'click': 'click',
            'sendKeys': 'fill',
            'clear': 'clear',
            'submit': 'press("Enter")',
            
            # Element state methods
            'getText': 'textContent',
            'getAttribute': 'getAttribute',
            'isDisplayed': 'isVisible',
            'isEnabled': 'isEnabled',
            'isSelected': 'isChecked',
            
            # Navigation methods
            'back': 'goBack',
            'forward': 'goForward',
            'refresh': 'reload',
        }
        
        # Locator strategy mappings
        self.locator_mappings = {
            'By.id': lambda value: f'#{value}',
            'By.className': lambda value: f'.{value}',
            'By.tagName': lambda value: value,
            'By.name': lambda value: f'[name="{value}"]',
            'By.linkText': lambda value: f'text="{value}"',
            'By.partialLinkText': lambda value: f'text*="{value}"',
            'By.cssSelector': lambda value: value,
            'By.xpath': lambda value: f'xpath={value}',
        }
        
        # Wait condition mappings
        self.wait_mappings = {
            'elementToBeClickable': 'visible',
            'visibilityOfElementLocated': 'visible',
            'presenceOfElementLocated': 'attached',
            'elementToBeSelected': 'visible',
            'textToBePresentInElement': 'visible',
        }
    
    def convert_file(self, file_path: str) -> str:
        """Convert a Java Selenium file to Playwright TypeScript"""
        with open(file_path, 'r', encoding='utf-8') as f:
            java_code = f.read()
        
        return self.convert_code(java_code)
    
    def convert_code(self, java_code: str) -> str:
        """Convert Java Selenium code string to Playwright TypeScript"""
        try:
            # Parse Java code into AST
            tree = javalang.parse.parse(java_code)
            
            # Extract class and method information
            class_info = self._extract_class_info(tree)
            
            # Generate TypeScript code
            typescript_code = self._generate_typescript_code(class_info, java_code)
            
            return typescript_code
            
        except Exception as e:
            # Fallback to regex-based conversion if AST parsing fails
            print(f"AST parsing failed: {e}. Falling back to regex conversion.")
            return self._regex_based_conversion(java_code)
    
    def _extract_class_info(self, tree) -> Dict:
        """Extract relevant information from Java AST"""
        class_info = {
            'class_name': '',
            'methods': [],
            'imports': [],
            'variables': []
        }
        
        # Extract imports
        if hasattr(tree, 'imports') and tree.imports:
            for imp in tree.imports:
                class_info['imports'].append(imp.path)
        
        # Extract class information
        for path, node in tree.filter(javalang.tree.ClassDeclaration):
            class_info['class_name'] = node.name
            
            # Extract methods
            for method_path, method_node in node.filter(javalang.tree.MethodDeclaration):
                method_info = {
                    'name': method_node.name,
                    'annotations': [],
                    'body': []
                }
                
                # Extract annotations (like @Test)
                if method_node.annotations:
                    for annotation in method_node.annotations:
                        method_info['annotations'].append(annotation.name)
                
                class_info['methods'].append(method_info)
        
        return class_info
    
    def _generate_typescript_code(self, class_info: Dict, original_code: str) -> str:
        """Generate TypeScript code from extracted class information"""
        # Start with TypeScript imports and setup
        typescript_lines = [
            "import { test, expect } from '@playwright/test';",
            "",
            f"test.describe('{class_info.get('class_name', 'Converted Test')}', () => {{",
            ""
        ]
        
        # Process each method
        for method in class_info.get('methods', []):
            if 'Test' in method.get('annotations', []) or method['name'].startswith('test'):
                test_name = self._camel_to_snake(method['name'])
                typescript_lines.extend([
                    f"  test('{test_name}', async ({{ page }}) => {{",
                    "    // Converted from Selenium Java code",
                    ""
                ])
                
                # Convert method body using regex patterns
                method_body = self._extract_method_body(original_code, method['name'])
                converted_body = self._convert_method_body(method_body)
                
                for line in converted_body:
                    if line.strip():
                        typescript_lines.append(f"    {line}")
                
                typescript_lines.extend([
                    "  });",
                    ""
                ])
        
        typescript_lines.append("});")
        
        return '\n'.join(typescript_lines)
    
    def _extract_method_body(self, java_code: str, method_name: str) -> str:
        """Extract method body from Java code using regex"""
        # Find method declaration and extract body
        pattern = rf'(public|private|protected)?\s*(void|String|\w+)\s+{method_name}\s*\([^)]*\)\s*\{{([^}}]*(?:\{{[^}}]*\}}[^}}]*)*)\}}'
        match = re.search(pattern, java_code, re.DOTALL)
        
        if match:
            return match.group(3)
        return ""
    
    def _convert_method_body(self, method_body: str) -> List[str]:
        """Convert Java method body to TypeScript"""
        lines = method_body.split('\n')
        converted_lines = []
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('//') or line.startswith('/*'):
                continue
            
            converted_line = self._convert_line(line)
            if converted_line:
                converted_lines.append(converted_line)
        
        return converted_lines
    
    def _convert_line(self, line: str) -> str:
        """Convert a single Java line to TypeScript"""
        # WebDriver initialization
        if re.search(r'WebDriver\s+\w+\s*=\s*new\s+\w+Driver', line):
            return "// Browser and page are provided by Playwright test fixture"
        
        # Navigation
        if '.get(' in line:
            url_match = re.search(r'\.get\("([^"]+)"\)', line)
            if url_match:
                return f'await page.goto("{url_match.group(1)}");'
        
        # Variable declarations with findElement
        var_pattern = r'WebElement\s+(\w+)\s*=\s*driver\.findElement\((By\.\w+)\("([^"]+)"\)\)'
        var_match = re.search(var_pattern, line)
        if var_match:
            var_name, by_method, locator_value = var_match.groups()
            if by_method in self.locator_mappings:
                playwright_locator = self.locator_mappings[by_method](locator_value)
                return f'const {var_name} = page.locator("{playwright_locator}");'
        
        # Direct element actions
        direct_pattern = r'driver\.findElement\((By\.\w+)\("([^"]+)"\)\)\.(\w+)\(([^)]*)\)'
        direct_match = re.search(direct_pattern, line)
        if direct_match:
            by_method, locator_value, action, args = direct_match.groups()
            
            if by_method in self.locator_mappings:
                playwright_locator = self.locator_mappings[by_method](locator_value)
            else:
                playwright_locator = locator_value
            
            if action == 'click':
                return f'await page.locator("{playwright_locator}").click();'
            elif action == 'sendKeys':
                text_match = re.search(r'"([^"]+)"', args)
                if text_match:
                    text = text_match.group(1)
                    return f'await page.locator("{playwright_locator}").fill("{text}");'
        
        # Variable method calls (e.g., usernameField.sendKeys("test"))
        var_action_pattern = r'(\w+)\.(\w+)\(([^)]*)\)'
        var_action_match = re.search(var_action_pattern, line)
        if var_action_match:
            var_name, action, args = var_action_match.groups()
            
            if action == 'sendKeys':
                text_match = re.search(r'"([^"]+)"', args)
                if text_match:
                    text = text_match.group(1)
                    return f'await {var_name}.fill("{text}");'
            elif action == 'click':
                return f'await {var_name}.click();'
            elif action == 'getText':
                return f'const text = await {var_name}.textContent();'
        
        # WebDriverWait patterns
        wait_pattern = r'wait\.until\(ExpectedConditions\.(\w+)\((By\.\w+)\("([^"]+)"\)\)\)'
        wait_match = re.search(wait_pattern, line)
        if wait_match:
            condition, by_method, locator_value = wait_match.groups()
            
            if by_method in self.locator_mappings:
                playwright_locator = self.locator_mappings[by_method](locator_value)
            else:
                playwright_locator = locator_value
            
            if condition in self.wait_mappings:
                state = self.wait_mappings[condition]
                return f'await page.locator("{playwright_locator}").waitFor({{ state: "{state}" }});'
        
        # String variable assignments
        if 'String ' in line and '=' in line and '.getText()' in line:
            return '// TODO: Convert string assignment with getText()'
        
        # Assertions
        if 'assert ' in line:
            if '.contains(' in line:
                return '// TODO: Convert assertion to expect().toContain()'
            else:
                return '// TODO: Convert assertion to expect()'
        
        # Quit/Close
        if '.quit()' in line or '.close()' in line:
            return '// Browser cleanup handled by Playwright test fixture'
        
        # Skip empty lines and comments
        if not line.strip() or line.strip().startswith('//'):
            return ''
        
        # Return original line as comment if no conversion found
        return f'// TODO: Convert - {line}'
    
    def _camel_to_snake(self, name: str) -> str:
        """Convert camelCase to snake_case"""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    def _regex_based_conversion(self, java_code: str) -> str:
        """Fallback regex-based conversion"""
        typescript_code = """import { test, expect } from '@playwright/test';

test('converted selenium test', async ({ page }) => {
  // Converted from Selenium Java code (regex-based fallback)
  
"""
        
        # Apply basic regex conversions
        conversion_patterns = [
            (r'WebDriver\s+(\w+)\s*=\s*new\s+ChromeDriver\(\)', r'// const browser = await playwright.chromium.launch(); const page = await browser.newPage();'),
            (r'(\w+)\.get\("([^"]+)"\)', r'await page.goto("\2");'),
            (r'driver\.findElement\(By\.id\("([^"]+)"\)\)\.click\(\)', r'await page.locator("#\1").click();'),
            (r'driver\.findElement\(By\.className\("([^"]+)"\)\)\.click\(\)', r'await page.locator(".\1").click();'),
            (r'driver\.findElement\(By\.xpath\("([^"]+)"\)\)\.click\(\)', r'await page.locator("xpath=\1").click();'),
            (r'driver\.findElement\(By\.cssSelector\("([^"]+)"\)\)\.click\(\)', r'await page.locator("\1").click();'),
            (r'driver\.findElement\(By\.linkText\("([^"]+)"\)\)\.click\(\)', r'await page.locator("text=\"\1\"").click();'),
            (r'driver\.findElement\(By\.id\("([^"]+)"\)\)\.sendKeys\("([^"]+)"\)', r'await page.locator("#\1").fill("\2");'),
            (r'driver\.findElement\(By\.className\("([^"]+)"\)\)\.sendKeys\("([^"]+)"\)', r'await page.locator(".\1").fill("\2");'),
            (r'WebElement\s+(\w+)\s*=\s*driver\.findElement\(By\.id\("([^"]+)"\)\)', r'const \1 = page.locator("#\2");'),
            (r'WebElement\s+(\w+)\s*=\s*driver\.findElement\(By\.className\("([^"]+)"\)\)', r'const \1 = page.locator(".\2");'),
            (r'WebElement\s+(\w+)\s*=\s*driver\.findElement\(By\.xpath\("([^"]+)"\)\)', r'const \1 = page.locator("xpath=\2");'),
            (r'(\w+)\.click\(\)', r'await \1.click();'),
            (r'(\w+)\.sendKeys\("([^"]+)"\)', r'await \1.fill("\2");'),
            (r'wait\.until\(ExpectedConditions\.elementToBeClickable\(By\.id\("([^"]+)"\)\)\)', r'await page.locator("#\1").waitFor({ state: "visible" });'),
            (r'wait\.until\(ExpectedConditions\.visibilityOfElementLocated\(By\.id\("([^"]+)"\)\)\)', r'await page.locator("#\1").waitFor({ state: "visible" });'),
            (r'(\w+)\.quit\(\)', r'// Browser cleanup handled by test fixture'),
        ]
        
        converted_lines = []
        lines = java_code.split('\n')
        
        for line in lines:
            converted_line = line
            
            # Apply conversion patterns
            for pattern, replacement in conversion_patterns:
                converted_line = re.sub(pattern, replacement, converted_line)
            
            # Skip imports and class declarations
            if (not converted_line.strip().startswith('import ') and 
                not converted_line.strip().startswith('public class') and
                not converted_line.strip().startswith('package ') and
                converted_line.strip()):
                
                if converted_line.strip() and not converted_line.startswith('  '):
                    converted_line = '  ' + converted_line.strip()
                
                converted_lines.append(converted_line)
        
        typescript_code += '\n'.join(converted_lines)
        typescript_code += "\n});\n"
        
        return typescript_code
    
    def get_supported_patterns(self) -> List[str]:
        """Return list of supported Selenium Java patterns"""
        return [
            'WebDriver initialization (ChromeDriver, FirefoxDriver, etc.)',
            'Navigation (get, navigate)',
            'Element finding (By.id, By.className, By.xpath, etc.)',
            'Element interaction (click, sendKeys, clear)',
            'Element state (getText, getAttribute, isDisplayed)',
            'WebDriverWait with ExpectedConditions',
            'Basic assertions',
            'Browser cleanup (quit, close)'
        ]

