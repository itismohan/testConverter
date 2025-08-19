from src.models.user import db
from datetime import datetime

class Conversion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original_filename = db.Column(db.String(255), nullable=False)
    converted_filename = db.Column(db.String(255), nullable=False)
    source_language = db.Column(db.String(20), nullable=False)  # 'java' or 'python'
    status = db.Column(db.String(20), nullable=False)  # 'success', 'failed', 'in_progress'
    error_message = db.Column(db.Text, nullable=True)
    lines_converted = db.Column(db.Integer, nullable=True)
    file_size = db.Column(db.Integer, nullable=True)  # in bytes
    conversion_time = db.Column(db.Float, nullable=True)  # in seconds
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Conversion {self.original_filename} -> {self.converted_filename}>'

    def to_dict(self):
        return {
            'id': self.id,
            'original_filename': self.original_filename,
            'converted_filename': self.converted_filename,
            'source_language': self.source_language,
            'status': self.status,
            'error_message': self.error_message,
            'lines_converted': self.lines_converted,
            'file_size': self.file_size,
            'conversion_time': self.conversion_time,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

