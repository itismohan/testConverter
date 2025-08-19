# Test Converter - Setup Guide

This guide will help you set up and run the Test Converter application on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python 3.11 or higher** - [Download Python](https://www.python.org/downloads/)
- **Node.js 20 or higher** - [Download Node.js](https://nodejs.org/)
- **pnpm** (recommended) or npm - Install with `npm install -g pnpm`

## Quick Start

### 1. Extract the Package
Extract the zip file to your desired location:
```bash
unzip test-converter-complete.zip
cd test-converter-complete
```

### 2. Backend Setup (Flask API)

Navigate to the backend directory:
```bash
cd selenium-playwright-converter
```

Create and activate a Python virtual environment:
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Install Python dependencies:
```bash
pip install -r requirements.txt
```

Initialize the database:
```bash
python -c "from src.main import app; from src.models.user import db; app.app_context().push(); db.create_all(); print(\'Database initialized successfully!\')"
```

### 3. Frontend Setup (React Application)

Open a new terminal and navigate to the frontend directory:
```bash
cd selenium-playwright-frontend
```

Install Node.js dependencies:
```bash
pnpm install
# or if using npm: npm install
```

### 4. Running the Application

#### Start the Backend (Terminal 1):
```bash
cd selenium-playwright-converter
source venv/bin/activate  # On Windows: venv\Scripts\activate
python src/main.py
```

The Flask API will start on `http://localhost:5000`

#### Start the Frontend (Terminal 2):
```bash
cd selenium-playwright-frontend
pnpm dev
# or if using npm: npm run dev
```

The React application will start on `http://localhost:5173`

### 5. Access the Application

Open your web browser and navigate to:
```
http://localhost:5173
```

You should see the Test Converter interface with two main tabs:
- **Convert Code**: Upload and convert your Selenium files
- **Dashboard**: View conversion statistics and history

## Usage Instructions

### Converting Files

1. **Single File Conversion**:
   - Click on the "Convert Code" tab
   - Drag and drop or click to select a `.java` or `.py` file
   - Click "Convert to Playwright" to start the conversion
   - Preview, copy, or download the converted TypeScript code

2. **Batch Conversion**:
   - Upload a ZIP archive containing multiple Selenium test files
   - The converter will process all supported files in the archive
   - Download individual converted files or the entire converted suite

3. **Supported File Types**:
   - Java Selenium files (`.java`)
   - Python Selenium files (`.py`)
   - ZIP archives (`.zip`) containing test suites
   - Maximum file size: 1000MB

### Dashboard Features

- **Statistics Overview**: Total conversions, success rates, and performance metrics
- **Language Breakdown**: Separate statistics for Java and Python conversions
- **Recent Conversions**: History of recent conversion attempts with detailed metadata
- **Real-time Updates**: Dashboard refreshes automatically every 30 seconds

## Troubleshooting

### Common Issues

1. **Port Already in Use**:
   - If port 5000 or 5173 is already in use, you can change the ports:
   - Backend: Set `PORT` environment variable or modify `src/main.py`
   - Frontend: The dev server will automatically suggest an alternative port

2. **Database Issues**:
   - If you encounter database errors, try reinitializing:
   ```bash
   cd selenium-playwright-converter
   rm -f src/database/app.db
   python -c "from src.main import app; from src.models.user import db; app.app_context().push(); db.create_all()"
   ```

3. **Module Not Found Errors**:
   - Ensure you\'ve activated the virtual environment for the backend
   - Verify all dependencies are installed with `pip list`

4. **Frontend Build Issues**:
   - Clear node modules and reinstall:
   ```bash
   cd selenium-playwright-frontend
   rm -rf node_modules package-lock.json
   pnpm install
   ```

### Performance Tips

1. **Large File Processing**:
   - For very large ZIP files, allow extra time for processing
   - Monitor the conversion progress in the browser console

2. **Memory Usage**:
   - The application is optimized for files up to 1000MB
   - For extremely large projects, consider splitting into smaller batches

## Development Mode

If you want to modify or extend the application:

### Backend Development
```bash
cd selenium-playwright-converter
source venv/bin/activate
export FLASK_ENV=development
python src/main.py
```

### Frontend Development
```bash
cd selenium-playwright-frontend
pnpm dev
```

The frontend will automatically reload when you make changes to the React components.

## Testing

### Run Backend Tests
```bash
cd selenium-playwright-converter
source venv/bin/activate
python -m pytest src/conversion_logic/test_*.py -v
```

### Test Conversion Logic
```bash
cd selenium-playwright-converter
source venv/bin/activate
python -c "
from src.conversion_logic.java_converter import JavaConverter
from src.conversion_logic.python_converter import PythonConverter

# Test Java conversion
java_converter = JavaConverter()
java_result = java_converter.convert_code(\'driver.get(\\"https://example.com\\")\')
print(\'Java conversion test:\', \'await page.goto\' in java_result)

# Test Python conversion
python_converter = PythonConverter()
python_result = python_converter.convert_code(\'driver.get(\\"https://example.com\\")\')
print(\'Python conversion test:\', \'await page.goto\' in python_result)
"
```

## Production Deployment

For production deployment, consider:

1. **Environment Variables**: Set up proper environment variables for database URLs, secret keys, etc.
2. **Web Server**: Use a production WSGI server like Gunicorn for the Flask backend
3. **Build Frontend**: Run `pnpm build` to create optimized production builds
4. **Reverse Proxy**: Use Nginx or Apache as a reverse proxy
5. **Database**: Consider using PostgreSQL or MySQL for production instead of SQLite

## Support

If you encounter any issues:

1. Check the console output for error messages
2. Verify all prerequisites are installed correctly
3. Ensure both backend and frontend are running
4. Check that no firewall is blocking the required ports

For additional support, refer to the main README.md file or create an issue in the project repository.

## File Structure

```
test-converter-complete/
├── README.md                           # Main project documentation
├── SETUP.md                           # This setup guide
├── selenium-playwright-converter/     # Backend (Flask API)
│   ├── src/
│   │   ├── main.py                    # Flask application entry point
│   │   ├── models/                    # Database models
│   │   ├── routes/                    # API endpoints
│   │   ├── conversion_logic/          # Core conversion algorithms
│   │   └── database/                  # SQLite database
│   └── requirements.txt               # Python dependencies
└── selenium-playwright-frontend/      # Frontend (React app)
    ├── src/
    │   ├── components/                # React components
    │   ├── theme.js                   # Material-UI theme
    │   └── App.jsx                    # Main app component
    ├── package.json                   # Node.js dependencies
    └── public/                        # Static assets
```

Happy converting! 🚀

