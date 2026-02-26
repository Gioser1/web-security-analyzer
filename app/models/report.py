from app import db
from datetime import datetime


class SecurityReport(db.Model):
    """Modelo para almacenar reportes de seguridad generados."""
    __tablename__ = 'security_reports'
    
    id = db.Column(db.Integer, primary_key=True)
    scan_id = db.Column(db.Integer, db.ForeignKey('scan_results.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    report_type = db.Column(db.String(50), default='PDF')  # PDF, HTML, JSON
    file_path = db.Column(db.String(512))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    file_size = db.Column(db.Integer)  # en bytes
    
    def to_dict(self):
        return {
            'id': self.id,
            'scan_id': self.scan_id,
            'title': self.title,
            'description': self.description,
            'report_type': self.report_type,
            'created_at': self.created_at.isoformat(),
            'file_size': self.file_size,
        }
    
    def __repr__(self):
        return f"<SecurityReport {self.title}>"
