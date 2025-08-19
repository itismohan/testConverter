from flask import Blueprint, jsonify, request, send_file
from werkzeug.utils import secure_filename
import os
import time
from datetime import datetime
from src.models.conversion import Conversion
from src.models.user import db
from src.conversion_logic.java_converter import JavaConverter
from src.conversion_logic.python_converter import PythonConverter

conversion_bp = Blueprint('conversion', __name__)

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'java', 'py', 'zip'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def ensure_upload_folder():
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

@conversion_bp.route('/convert', methods=['POST'])
def convert_code():
    """Convert Selenium code to Playwright-TypeScript"""
    ensure_upload_folder()
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    filename = secure_filename(file.filename)
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)
    
    # Get file size
    file_size = os.path.getsize(file_path)
    
    # Determine source language
    source_language = 'java' if filename.endswith('.java') else 'python' if filename.endswith('.py') else 'zip'
    
    # Create conversion record
    conversion = Conversion(
        original_filename=filename,
        converted_filename='',
        source_language=source_language,
        status='in_progress',
        file_size=file_size
    )
    db.session.add(conversion)
    db.session.commit()
    
    try:
        start_time = time.time()
        
        # Perform conversion based on file type
        if source_language == 'java':
            converter = JavaConverter()
            converted_code = converter.convert_file(file_path)
        elif source_language == 'python':
            converter = PythonConverter()
            converted_code = converter.convert_file(file_path)
        else:  # zip file
            # TODO: Handle zip file conversion
            converted_code = "// ZIP file conversion not yet implemented"
        
        conversion_time = time.time() - start_time
        
        # Save converted file
        converted_filename = f"converted_{filename.rsplit('.', 1)[0]}.ts"
        converted_file_path = os.path.join(UPLOAD_FOLDER, converted_filename)
        
        with open(converted_file_path, 'w') as f:
            f.write(converted_code)
        
        # Count lines
        lines_converted = len(converted_code.split('\n'))
        
        # Update conversion record
        conversion.converted_filename = converted_filename
        conversion.status = 'success'
        conversion.lines_converted = lines_converted
        conversion.conversion_time = conversion_time
        db.session.commit()
        
        return jsonify({
            'success': True,
            'converted_code': converted_code,
            'conversion_id': conversion.id,
            'download_url': f'/api/download/{converted_filename}',
            'stats': {
                'lines_converted': lines_converted,
                'conversion_time': conversion_time,
                'file_size': file_size
            }
        })
        
    except Exception as e:
        # Update conversion record with error
        conversion.status = 'failed'
        conversion.error_message = str(e)
        db.session.commit()
        
        return jsonify({
            'success': False,
            'error': str(e),
            'conversion_id': conversion.id
        }), 500

@conversion_bp.route('/dashboard', methods=['GET'])
def get_dashboard_data():
    """Get conversion statistics for dashboard"""
    conversions = Conversion.query.order_by(Conversion.created_at.desc()).limit(100).all()
    
    # Calculate statistics
    total_conversions = Conversion.query.count()
    successful_conversions = Conversion.query.filter_by(status='success').count()
    failed_conversions = Conversion.query.filter_by(status='failed').count()
    
    return jsonify({
        'statistics': {
            'total_conversions': total_conversions,
            'successful_conversions': successful_conversions,
            'failed_conversions': failed_conversions,
            'success_rate': (successful_conversions / total_conversions * 100) if total_conversions > 0 else 0
        },
        'recent_conversions': [conversion.to_dict() for conversion in conversions]
    })

@conversion_bp.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    """Download converted file"""
    ensure_upload_folder()
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    return send_file(file_path, as_attachment=True, download_name=filename)

