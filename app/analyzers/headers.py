"""
Módulo para analizar headers de seguridad HTTP.
"""
import requests
from typing import Dict, List, Tuple


class SecurityHeaderAnalyzer:
    """Analiza los headers de seguridad de un sitio web."""
    
    # Headers de seguridad recomendados y sus descripciones
    SECURITY_HEADERS = {
        'Strict-Transport-Security': {
            'importance': 'CRITICAL',
            'description': 'Fuerza el uso de HTTPS',
            'penalty': 20
        },
        'X-Content-Type-Options': {
            'importance': 'HIGH',
            'description': 'Previene MIME sniffing attacks',
            'penalty': 15
        },
        'X-Frame-Options': {
            'importance': 'HIGH',
            'description': 'Previene clickjacking attacks',
            'penalty': 15
        },
        'Content-Security-Policy': {
            'importance': 'HIGH',
            'description': 'Controla recursos que puede cargar la página',
            'penalty': 15
        },
        'X-XSS-Protection': {
            'importance': 'MEDIUM',
            'description': 'Protección contra XSS attacks',
            'penalty': 10
        },
        'Referrer-Policy': {
            'importance': 'MEDIUM',
            'description': 'Controla qué información de referrer se envía',
            'penalty': 10
        },
        'Permissions-Policy': {
            'importance': 'MEDIUM',
            'description': 'Controla permisos de navegador (Features)',
            'penalty': 10
        }
    }
    
    def __init__(self, url: str, timeout: int = 10):
        self.url = url
        self.timeout = timeout
        self.headers_found = {}
        self.headers_missing = {}
        self.score = 0
        self.vulnerabilities = []
        
    def analyze(self) -> Dict:
        """Realiza el análisis de headers de seguridad."""
        try:
            response = self._get_response()
            if response is None:
                return {'error': 'No se pudo conectar al sitio web'}
            
            self._check_headers(response.headers)
            self._check_insecure_headers(response.headers)
            self._calculate_score()
            
            return {
                'headers_found': self.headers_found,
                'headers_missing': self.headers_missing,
                'score': self.score,
                'vulnerabilities': self.vulnerabilities,
                'total_checks': len(self.SECURITY_HEADERS),
                'passed_checks': len(self.headers_found)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def _get_response(self) -> requests.Response:
        """Obtiene la respuesta del servidor."""
        try:
            response = requests.head(
                self.url,
                timeout=self.timeout,
                allow_redirects=True,
                verify=False
            )
            return response
        except:
            # Si HEAD falla, intenta con GET
            try:
                response = requests.get(
                    self.url,
                    timeout=self.timeout,
                    allow_redirects=True,
                    verify=False
                )
                return response
            except:
                return None
    
    def _check_headers(self, headers: Dict):
        """Verifica los headers de seguridad."""
        for header, info in self.SECURITY_HEADERS.items():
            if header in headers:
                self.headers_found[header] = {
                    'value': headers[header][:100],  # Limita a 100 caracteres
                    'importance': info['importance'],
                    'description': info['description']
                }
            else:
                self.headers_missing[header] = {
                    'importance': info['importance'],
                    'description': info['description'],
                    'penalty': info['penalty']
                }
    
    def _check_insecure_headers(self, headers: Dict):
        """Verifica headers que revelan información sensible."""
        insecure_headers = {
            'Server': 'Expone información del servidor',
            'X-Powered-By': 'Revela tecnología usada',
            'X-AspNet-Version': 'Revela versión de ASP.NET',
        }
        
        for header, description in insecure_headers.items():
            if header in headers:
                self.vulnerabilities.append({
                    'type': 'Information Disclosure',
                    'header': header,
                    'value': headers[header][:50],
                    'description': description,
                    'severity': 'MEDIUM'
                })
    
    def _calculate_score(self):
        """Calcula el score basado en headers encontrados."""
        total_penalty = 0
        for header, info in self.headers_missing.items():
            total_penalty += info.get('penalty', 0)
        
        # Score máximo es 100
        self.score = max(0, 100 - total_penalty)
