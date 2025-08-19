import ast
import re
import os
from typing import Dict, List, Optional, Tuple

class EnhancedPythonConverter:
    """Enhanced Selenium Python to Playwright TypeScript converter using AST parsing"""
    
    def __init__(self):
        # Selenium to Playwright method mappings
        self.method_mappings = {
            # WebDriver methods
            'get': 'goto',
            'quit': 'close',
            'close': 'close',
            
            # Element interaction methods
            'click': 'click',
            'send_keys': 'fill',
            'clear': 'clear',
            'submit': 'press("Enter")',
            
            # Element state methods
            'text': 'textContent',
            'get_attribute': 'getAttribute',
            'is_displayed': 'isVisible',
            'is_enabled': 'isEnabled',
            'is_selected': 'isChecked',
            
            # Navigation methods
            'back': 'goBack',
            'forward': 'goForward',
            'refresh': 'reload',
        }
        
        # Locator strategy mappings
        self.locator_mappings = {
            'By.ID': lambda value: f'#{value}',
            'By.CLASS_NAME': lambda value: f'.{value}',
            'By.TAG_NAME': lambda value: value,
            'By.NAME': lambda value: f'[name="{value}"]',
            'By.LINK_TEXT': lambda value: f'text="{value}"',
            'By.PARTIAL_LINK_TEXT': lambda value: f'text*="{value}"',
            'By.CSS_SELECTOR': lambda value: value,
            'By.XPATH': lambda value: f'xpath={value}',
        }
        
        # Wait condition mappings
        self.wait_mappings = {
            'element_to_be_clickable': 'visible',
            'visibility_of_element_located': 'visible',
            'presence_of_element_located': 'attached',
            'element_to_be_selected': 'visible',
            'text_to_be_present_in_element': 'visible',
        }
    
    def convert_file(self, file_path: str) -> str:
        """Convert a Python Selenium file to Playwright TypeScript"""
        with open(file_path, 'r', encoding='utf-8') as f:
            python_code = f.read()
        
        return self.convert_code(python_code)
    
    def convert_code(self, python_code: str) -> str:
        """Convert Python Selenium code string to Playwright TypeScript"""
        try:
            # Parse Python code into AST
            tree = ast.parse(python_code)
            
            # Extract class and method information
            class_info = self._extract_class_info(tree)
            
            # Generate TypeScript code
            typescript_code = self._generate_typescript_code(class_info, python_code)
            
            return typescript_code
            
        except Exception as e:
            # Fallback to regex-based conversion if AST parsing fails
            print(f"AST parsing failed: {e}. Falling back to regex conversion.")
            return self._regex_based_conversion(python_code)
    
    def _extract_class_info(self, tree) -> Dict:
        """Extract relevant information from Python AST"""
        class_info = {
            'class_name': '',
            'methods': [],
            'imports': [],
            'variables': []
        }
        
        # Extract imports
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    class_info['imports'].append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    class_info['imports'].append(node.module)
        
        # Extract class information
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                class_info['class_name'] = node.name
                
                # Extract methods
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        method_info = {
                            'name': item.name,
                            'decorators': [],
                            'body': []
                        }
                        
                        # Extract decorators
                        for decorator in item.decorator_list:
                            if isinstance(decorator, ast.Name):
                                method_info['decorators'].append(decorator.id)
                        
                        class_info['methods'].append(method_info)
        
        return class_info
    
    def _generate_typescript_code(self, class_info: Dict, original_code: str) -> str:
        """Generate TypeScript code from extracted class information"""
        # Start with TypeScript imports and setup
        typescript_lines = [
            "import { test, expect } from '@playwright/test';",
            "",
        ]
        
        # Check if we have a class structure
        if class_info.get('class_name') and class_info.get('methods'):
            typescript_lines.extend([
                f"test.describe('{class_info.get('class_name', 'Converted Test')}', () => {{",
                ""
            ])
            
            # Process each method
            for method in class_info.get('methods', []):
                if method['name'].startswith('test_') or 'test' in method.get('decorators', []):
                    test_name = method['name'].replace('_', ' ')
                    typescript_lines.extend([
                        f"  test('{test_name}', async ({{ page }}) => {{",
                        "    // Converted from Selenium Python code",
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
        else:
            # Handle simple code without class structure
            typescript_lines.extend([
                "test('converted selenium test', async ({ page }) => {",
                "  // Converted from Selenium Python code",
                ""
            ])
            
            # Convert the entire code as a single test
            converted_body = self._convert_method_body(original_code)
            
            for line in converted_body:
                if line.strip():
                    typescript_lines.append(f"  {line}")
            
            typescript_lines.extend([
                "});",
                ""
            ])
        
        return '\n'.join(typescript_lines)
    
    def _extract_method_body(self, python_code: str, method_name: str) -> str:
        """Extract method body from Python code using regex"""
        # Find method definition and extract body
        pattern = rf'def\s+{method_name}\s*\([^)]*\):\s*\n((?:\s+.*\n?)*)'
        match = re.search(pattern, python_code, re.MULTILINE)
        
        if match:
            return match.group(1)
        return ""
    
    def _convert_method_body(self, method_body: str) -> List[str]:
        """Convert Python method body to TypeScript"""
        lines = method_body.split('\n')
        converted_lines = []
        
        for line in lines:
            # Remove leading whitespace but preserve relative indentation
            stripped_line = line.lstrip()
            if not stripped_line or stripped_line.startswith('#'):
                continue
            
            converted_line = self._convert_line(stripped_line)
            if converted_line:
                converted_lines.append(converted_line)
        
        return converted_lines
    
    def _convert_line(self, line: str) -> str:
        """Convert a single Python line to TypeScript"""
        # WebDriver initialization
        if re.search(r'driver\s*=\s*webdriver\.\w+', line) or re.search(r'self\.driver\s*=\s*webdriver\.\w+', line):
            return "// Browser and page are provided by Playwright test fixture"
        
        # Navigation
        if '.get(' in line:
            url_match = re.search(r'\.get\("([^"]+)"\)', line)
            if url_match:
                return f'await page.goto("{url_match.group(1)}");'
        
        # Variable assignments with find_element
        var_pattern = r'(\w+)\s*=\s*(?:self\.)?driver\.find_element\(By\.(\w+),\s*"([^"]+)"\)'
        var_match = re.search(var_pattern, line)
        if var_match:
            var_name, by_method, locator_value = var_match.groups()
            by_key = f'By.{by_method}'
            if by_key in self.locator_mappings:
                playwright_locator = self.locator_mappings[by_key](locator_value)
                return f'{var_name} = page.locator("{playwright_locator}");'
        
        # Direct element actions
        direct_pattern = r'(?:self\.)?driver\.find_element\(By\.(\w+),\s*"([^"]+)"\)\.(\w+)\(([^)]*)\)'
        direct_match = re.search(direct_pattern, line)
        if direct_match:
            by_method, locator_value, action, args = direct_match.groups()
            
            by_key = f'By.{by_method}'
            if by_key in self.locator_mappings:
                playwright_locator = self.locator_mappings[by_key](locator_value)
            else:
                playwright_locator = locator_value
            
            if action == 'click':
                return f'await page.locator("{playwright_locator}").click();'
            elif action == 'send_keys':
                text_match = re.search(r'"([^"]+)"', args)
                if text_match:
                    text = text_match.group(1)
                    return f'await page.locator("{playwright_locator}").fill("{text}");'
        
        # Variable method calls
        var_action_pattern = r'(\w+)\.(\w+)\(([^)]*)\)'
        var_action_match = re.search(var_action_pattern, line)
        if var_action_match:
            var_name, action, args = var_action_match.groups()
            
            # Skip self.driver and self.wait calls
            if var_name in ['self', 'driver'] or 'wait' in var_name:
                pass
            else:
                if action == 'send_keys':
                    text_match = re.search(r'"([^"]+)"', args)
                    if text_match:
                        text = text_match.group(1)
                        return f'await {var_name}.fill("{text}");'
                elif action == 'click':
                    return f'await {var_name}.click();'
                elif action == 'text':
                    return f'text = await {var_name}.textContent();'
        
        # WebDriverWait patterns
        wait_pattern = r'(?:self\.)?wait\.until\(EC\.(\w+)\(\(By\.(\w+),\s*"([^"]+)"\)\)\)'
        wait_match = re.search(wait_pattern, line)
        if wait_match:
            condition, by_method, locator_value = wait_match.groups()
            
            by_key = f'By.{by_method}'
            if by_key in self.locator_mappings:
                playwright_locator = self.locator_mappings[by_key](locator_value)
            else:
                playwright_locator = locator_value
            
            if condition in self.wait_mappings:
                state = self.wait_mappings[condition]
                return f'await page.locator("{playwright_locator}").waitFor({{ state: "{state}" }});'
        
        # Assertions
        if line.startswith('assert '):
            if 'in ' in line and 'page_source' in line:
                text_match = re.search(r'assert\s+"([^"]+)"\s+in', line)
                if text_match:
                    text = text_match.group(1)
                    return f'await expect(page).toContainText("{text}");'
            elif '.is_displayed()' in line:
                return '// TODO: Convert assertion to expect().toBeVisible()'
            else:
                return '// TODO: Convert assertion to expect()'
        
        # Quit/Close
        if '.quit()' in line or '.close()' in line:
            return '// Browser cleanup handled by Playwright test fixture'
        
        # Skip method definitions, class definitions, and other Python constructs
        if (line.startswith('def ') or 
            line.startswith('class ') or 
            line.startswith('if __name__') or
            line.startswith('unittest.main') or
            not line.strip() or 
            line.strip().startswith('#')):
            return ''
        
        # Return original line as comment if no conversion found
        return f'// TODO: Convert - {line}'
    
    def _regex_based_conversion(self, python_code: str) -> str:
        """Fallback regex-based conversion"""
        typescript_code = """import { test, expect } from '@playwright/test';

test('converted selenium test', async ({ page }) => {
  // Converted from Selenium Python code (regex-based fallback)
  
"""
        
        # Apply basic regex conversions
        conversion_patterns = [
            (r'driver\s*=\s*webdriver\.Chrome\(\)', r'// const browser = await playwright.chromium.launch(); const page = await browser.newPage();'),
            (r'driver\s*=\s*webdriver\.Firefox\(\)', r'// const browser = await playwright.firefox.launch(); const page = await browser.newPage();'),
            (r'driver\.get\("([^"]+)"\)', r'await page.goto("\1");'),
            (r'driver\.find_element\(By\.ID,\s*"([^"]+)"\)\.click\(\)', r'await page.locator("#\1").click();'),
            (r'driver\.find_element\(By\.CLASS_NAME,\s*"([^"]+)"\)\.click\(\)', r'await page.locator(".\1").click();'),
            (r'driver\.find_element\(By\.XPATH,\s*"([^"]+)"\)\.click\(\)', r'await page.locator("xpath=\1").click();'),
            (r'driver\.find_element\(By\.CSS_SELECTOR,\s*"([^"]+)"\)\.click\(\)', r'await page.locator("\1").click();'),
            (r'driver\.find_element\(By\.ID,\s*"([^"]+)"\)\.send_keys\("([^"]+)"\)', r'await page.locator("#\1").fill("\2");'),
            (r'driver\.find_element\(By\.CLASS_NAME,\s*"([^"]+)"\)\.send_keys\("([^"]+)"\)', r'await page.locator(".\1").fill("\2");'),
            (r'(\w+)\s*=\s*driver\.find_element\(By\.ID,\s*"([^"]+)"\)', r'\1 = page.locator("#\2");'),
            (r'(\w+)\s*=\s*driver\.find_element\(By\.CLASS_NAME,\s*"([^"]+)"\)', r'\1 = page.locator(".\2");'),
            (r'(\w+)\s*=\s*driver\.find_element\(By\.XPATH,\s*"([^"]+)"\)', r'\1 = page.locator("xpath=\2");'),
            (r'(\w+)\.click\(\)', r'await \1.click();'),
            (r'(\w+)\.send_keys\("([^"]+)"\)', r'await \1.fill("\2");'),
            (r'WebDriverWait\(driver,\s*(\d+)\)\.until\(EC\.element_to_be_clickable\(\(By\.ID,\s*"([^"]+)"\)\)\)', r'await page.locator("#\2").waitFor({ state: "visible", timeout: \1000 });'),
            (r'assert\s+"([^"]+)"\s+in\s+driver\.page_source', r'await expect(page).toContainText("\1");'),
            (r'driver\.quit\(\)', r'// Browser cleanup handled by test fixture'),
        ]
        
        converted_lines = []
        lines = python_code.split('\n')
        
        for line in lines:
            converted_line = line.strip()
            
            # Skip empty lines, imports, and class definitions
            if (not converted_line or 
                converted_line.startswith('from ') or 
                converted_line.startswith('import ') or
                converted_line.startswith('class ') or
                converted_line.startswith('def ') or
                converted_line.startswith('@') or
                converted_line.startswith('if __name__')):
                continue
            
            # Apply conversion patterns
            for pattern, replacement in conversion_patterns:
                converted_line = re.sub(pattern, replacement, converted_line)
            
            if converted_line and not converted_line.startswith('  '):
                converted_line = '  ' + converted_line
            
            converted_lines.append(converted_line)
        
        typescript_code += '\n'.join(converted_lines)
        typescript_code += "\n});\n"
        
        return typescript_code
    
    def get_supported_patterns(self) -> List[str]:
        """Return list of supported Selenium Python patterns"""
        return [
            'WebDriver initialization (webdriver.Chrome, webdriver.Firefox, etc.)',
            'Navigation (get)',
            'Element finding (By.ID, By.CLASS_NAME, By.XPATH, etc.)',
            'Element interaction (click, send_keys, clear)',
            'Element state (text, get_attribute, is_displayed)',
            'WebDriverWait with EC conditions',
            'Basic assertions',
            'Browser cleanup (quit, close)'
        ]

