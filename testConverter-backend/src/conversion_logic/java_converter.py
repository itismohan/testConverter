from .enhanced_java_converter import EnhancedJavaConverter

class JavaConverter:
    """Wrapper for enhanced Java converter to maintain API compatibility"""
    
    def __init__(self):
        self.enhanced_converter = EnhancedJavaConverter()
    
    def convert_file(self, file_path):
        """Convert a Java Selenium file to Playwright TypeScript"""
        return self.enhanced_converter.convert_file(file_path)
    
    def convert_code(self, java_code):
        """Convert Java Selenium code string to Playwright TypeScript"""
        return self.enhanced_converter.convert_code(java_code)
    
    def get_supported_patterns(self):
        """Return list of supported Selenium Java patterns"""
        return self.enhanced_converter.get_supported_patterns()

