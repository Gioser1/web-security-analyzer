from app import db
from datetime import datetime
import json


class ScanResult(db.Model):
    """Modelo para almacenar resultados de escaneo."""
    __tablename__ = 'scan_results'
    
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(255), nullable=False, index=True)
    status_code = db.Column(db.Integer)
    ssl_grade = db.Column(db.String(5))
    security_score = db.Column(db.Float, default=0.0)
    risk_level = db.Column(db.String(20), default='UNKNOWN')  # LOW, MEDIUM, HIGH, CRITICAL
    scan_date = db.Column(db.DateTime, default=datetime.utcnow)
    headers_analysis = db.Column(db.JSON)
    ssl_analysis = db.Column(db.JSON)
    technologies = db.Column(db.JSON)
    vulnerabilities = db.Column(db.JSON)
    recommendations = db.Column(db.JSON)
    error_message = db.Column(db.Text)
    scan_time = db.Column(db.Float)  # en segundos
    
    def to_dict(self):
        """Convertir a diccionario."""
        return {
            'id': self.id,
            'url': self.url,
            'status_code': self.status_code,
            'ssl_grade': self.ssl_grade,
            'security_score': round(self.security_score, 2),
            'risk_level': self.risk_level,
            'scan_date': self.scan_date.isoformat(),
            'headers_analysis': self.headers_analysis or {},
            'ssl_analysis': self.ssl_analysis or {},
            'technologies': self.technologies or {},
            'vulnerabilities': self.vulnerabilities or {},
            'recommendations': self.recommendations or [],
            'scan_time': round(self.scan_time, 2) if self.scan_time else None,
        }
    
    def __repr__(self):
        return f"<ScanResult {self.url} - {self.risk_level}>"
