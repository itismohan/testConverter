from .enhanced_python_converter import EnhancedPythonConverter

class PythonConverter:
    """Wrapper for enhanced Python converter to maintain API compatibility"""
    
    def __init__(self):
        self.enhanced_converter = EnhancedPythonConverter()
    
    def convert_file(self, file_path):
        """Convert a Python Selenium file to Playwright TypeScript"""
        return self.enhanced_converter.convert_file(file_path)
    
    def convert_code(self, python_code):
        """Convert Python Selenium code string to Playwright TypeScript"""
        return self.enhanced_converter.convert_code(python_code)
    
    def get_supported_patterns(self):
        """Return list of supported Selenium Python patterns"""
        return self.enhanced_converter.get_supported_patterns()
    
    def analyze_python_ast(self, python_code):
        """Analyze Python code using AST for more sophisticated conversion"""
        return self.enhanced_converter._extract_class_info(python_code)

