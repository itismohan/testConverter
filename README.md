# PLAYSHIFT : Selnium to Playwright Test Converter tool

A comprehensive web application that converts Selenium automation code (Java/Python) to Playwright TypeScript, featuring an enterprise-grade UI, real-time conversion dashboard, and advanced file processing capabilities.

## Features

### 🚀 Core Functionality
- **Multi-language Support**: Convert Java and Python Selenium code to Playwright TypeScript
- **Batch Processing**: Upload and convert multiple files or entire ZIP archives
- **Real-time Conversion**: Live progress tracking and status updates
- **Advanced AST Parsing**: Sophisticated code analysis for accurate conversions

### 📊 Dashboard & Analytics
- **Conversion Statistics**: Track success rates, processing times, and file metrics
- **Real-time Monitoring**: Live dashboard with conversion history
- **Performance Metrics**: Detailed analytics on conversion patterns and efficiency
- **Export Capabilities**: Download converted files individually or in batches

### 💼 Enterprise UI/UX
- **Professional Design**: Material-UI based enterprise interface
- **Drag & Drop**: Intuitive file upload with drag-and-drop support
- **Responsive Layout**: Optimized for desktop and mobile devices
- **Accessibility**: WCAG compliant with keyboard navigation support

### 🔧 Technical Features
- **Large File Support**: Handle files up to 1000MB
- **ZIP Archive Processing**: Extract and convert entire test suites
- **Code Preview**: Syntax-highlighted preview of converted code
- **Copy to Clipboard**: One-click code copying functionality
- **Download Management**: Organized file downloads with metadata

## Architecture

### Backend (Flask)
- **RESTful API**: Clean API endpoints for file upload, conversion, and dashboard data
- **SQLite Database**: Conversion history and statistics storage
- **File Management**: Secure file handling with temporary storage
- **Error Handling**: Comprehensive error reporting and logging

### Frontend (React)
- **Material-UI Components**: Professional, accessible UI components
- **State Management**: Efficient React state management
- **Real-time Updates**: Live dashboard updates and progress tracking
- **Responsive Design**: Mobile-first responsive layout

### Conversion Engine
- **AST-based Parsing**: Advanced Abstract Syntax Tree analysis
- **Pattern Matching**: Comprehensive Selenium to Playwright pattern conversion
- **Error Recovery**: Graceful handling of unsupported patterns
- **Metadata Extraction**: Detailed conversion statistics and metrics

## Installation & Setup

### Prerequisites
- Python 3.11+
- Node.js 20+
- npm/pnpm

### Backend Setup
```bash
cd selenium-playwright-converter
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend Setup
```bash
cd selenium-playwright-frontend
pnpm install
```

### Database Initialization
```bash
cd selenium-playwright-converter
source venv/bin/activate
python -c "from src.main import app; from src.models.user import db; app.app_context().push(); db.create_all()"
```

## Running the Application

### Development Mode

1. **Start the Backend**:
```bash
cd selenium-playwright-converter
source venv/bin/activate
python src/main.py
```
The Flask API will be available at `http://localhost:5000`

2. **Start the Frontend**:
```bash
cd selenium-playwright-frontend
pnpm dev
```
The React application will be available at `http://localhost:5173`

### Production Deployment

The application includes deployment configurations for both frontend and backend services. Use the provided deployment scripts for production environments.

## Usage

### Converting Single Files
1. Navigate to the "Convert Code" tab
2. Drag and drop or click to select a `.java` or `.py` file
3. Click "Convert to Playwright" to start the conversion
4. Preview the converted code and download or copy to clipboard

### Batch Conversion
1. Upload a ZIP archive containing multiple Selenium test files
2. The converter will process all supported files in the archive
3. Download individual converted files or the entire converted suite

### Dashboard Monitoring
1. Navigate to the "Dashboard" tab to view:
   - Total conversions and success rates
   - Language-specific statistics
   - Recent conversion history
   - Performance metrics and trends

## Supported Conversion Patterns

### Java Selenium → Playwright TypeScript
- WebDriver initialization (ChromeDriver, FirefoxDriver, etc.)
- Navigation methods (`get`, `navigate`)
- Element finding (`By.id`, `By.className`, `By.xpath`, etc.)
- Element interactions (`click`, `sendKeys`, `clear`)
- WebDriverWait with ExpectedConditions
- Basic assertions and browser cleanup

### Python Selenium → Playwright TypeScript
- WebDriver initialization (`webdriver.Chrome`, `webdriver.Firefox`)
- Navigation methods (`get`)
- Element finding (`By.ID`, `By.CLASS_NAME`, `By.XPATH`, etc.)
- Element interactions (`click`, `send_keys`, `clear`)
- WebDriverWait with EC conditions
- Assertions and browser cleanup

## API Documentation

### Conversion Endpoints
- `POST /api/convert` - Convert uploaded file(s)
- `GET /api/download/{conversion_id}` - Download converted file
- `GET /api/dashboard` - Get dashboard statistics

### Request/Response Examples
```javascript
// Convert file
const formData = new FormData();
formData.append('file', file);
const response = await fetch('/api/convert', {
  method: 'POST',
  body: formData
});

// Dashboard data
const dashboard = await fetch('/api/dashboard');
const data = await dashboard.json();
```

## File Structure
```
selenium-playwright-converter/
├── src/
│   ├── main.py                 # Flask application entry point
│   ├── models/                 # Database models
│   ├── routes/                 # API route handlers
│   ├── conversion_logic/       # Core conversion algorithms
│   └── database/              # SQLite database files
├── requirements.txt           # Python dependencies
└── README.md

selenium-playwright-frontend/
├── src/
│   ├── components/            # React components
│   ├── theme.js              # Material-UI theme configuration
│   └── App.jsx               # Main application component
├── package.json              # Node.js dependencies
└── public/                   # Static assets
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Testing

### Backend Tests
```bash
cd selenium-playwright-converter
source venv/bin/activate
python -m pytest src/conversion_logic/test_*.py -v
```

### Frontend Tests
```bash
cd selenium-playwright-frontend
pnpm test
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, please open an issue on the GitHub repository or contact the development team.

## Changelog

### v1.0.0
- Initial release with Java and Python conversion support
- Enterprise UI with Material-UI
- Dashboard with real-time statistics
- Batch processing and ZIP archive support
- Advanced AST-based conversion engine

