"""
Módulo para analizar certificados SSL/TLS.
"""
import ssl
import socket
from datetime import datetime
from typing import Dict
from urllib.parse import urlparse


class SSLAnalyzer:
    """Analiza la configuración SSL/TLS de un sitio web."""
    
    def __init__(self, url: str, timeout: int = 10):
        self.url = url
        self.timeout = timeout
        self.hostname = self._extract_hostname()
        self.port = 443
        self.cert_details = {}
        self.vulnerabilities = []
        self.score = 100
        
    def analyze(self) -> Dict:
        """Realiza el análisis de SSL/TLS."""
        try:
            cert = self._get_certificate()
            if cert is None:
                return {'error': 'No se pudo obtener el certificado SSL'}
            
            self._parse_certificate(cert)
            self._check_certificate_validity()
            self._check_protocol_version()
            
            return {
                'cert_details': self.cert_details,
                'vulnerabilities': self.vulnerabilities,
                'score': self.score,
                'grade': self._calculate_grade()
            }
        except Exception as e:
            return {'error': str(e)}
    
    def _extract_hostname(self) -> str:
        """Extrae el hostname de la URL."""
        try:
            parsed = urlparse(self.url)
            hostname = parsed.netloc or parsed.path
            return hostname.split(':')[0] if ':' in hostname else hostname
        except:
            return 'localhost'
    
    def _get_certificate(self) -> Dict:
        """Obtiene el certificado SSL del servidor."""
        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            
            with socket.create_connection((self.hostname, self.port), timeout=self.timeout) as sock:
                with context.wrap_socket(sock, server_hostname=self.hostname) as ssock:
                    cert = ssock.getpeercert()
                    return cert
        except:
            return None
    
    def _parse_certificate(self, cert: Dict):
        """Extrae información del certificado."""
        if 'subject' in cert:
            subject = dict(x[0] for x in cert['subject'])
            self.cert_details['common_name'] = subject.get('commonName', 'N/A')
            self.cert_details['organization'] = subject.get('organizationName', 'N/A')
            self.cert_details['country'] = subject.get('countryName', 'N/A')
        
        if 'issuer' in cert:
            issuer = dict(x[0] for x in cert['issuer'])
            self.cert_details['issuer'] = issuer.get('commonName', 'N/A')
        
        if 'notBefore' in cert:
            self.cert_details['valid_from'] = cert['notBefore']
        
        if 'notAfter' in cert:
            self.cert_details['valid_until'] = cert['notAfter']
            self.cert_details['expires_in_days'] = self._days_until_expiration(cert['notAfter'])
    
    def _days_until_expiration(self, expiration_date_str: str) -> int:
        """Calcula los días hasta que expire el certificado."""
        try:
            exp_date = datetime.strptime(expiration_date_str, '%b %d %H:%M:%S %Y %Z')
            days_left = (exp_date - datetime.utcnow()).days
            return max(0, days_left)
        except:
            return -1
    
    def _check_certificate_validity(self):
        """Verifica la validez del certificado."""
        if 'expires_in_days' in self.cert_details:
            days = self.cert_details['expires_in_days']
            if days < 0:
                self.vulnerabilities.append({
                    'type': 'Expired Certificate',
                    'severity': 'CRITICAL',
                    'description': 'El certificado SSL ha expirado'
                })
                self.score -= 50
            elif days < 30:
                self.vulnerabilities.append({
                    'type': 'Soon to Expire',
                    'severity': 'HIGH',
                    'description': f'El certificado vencerá en {days} días'
                })
                self.score -= 20
            elif days < 90:
                self.vulnerabilities.append({
                    'type': 'Expiration Warning',
                    'severity': 'MEDIUM',
                    'description': f'El certificado vencerá en {days} días'
                })
                self.score -= 5
    
    def _check_protocol_version(self):
        """Verifica la versión del protocolo SSL/TLS."""
        # En una implementación real, se verificaría la versión del protocolo
        # Por ahora asumimos TLS 1.2+ es seguro
        pass
    
    def _calculate_grade(self) -> str:
        """Calcula el grado basado en el score."""
        if self.score >= 90:
            return 'A'
        elif self.score >= 80:
            return 'B'
        elif self.score >= 70:
            return 'C'
        elif self.score >= 60:
            return 'D'
        else:
            return 'F'
