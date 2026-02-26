"""
Módulo para crear el analizador completo de seguridad.
"""
import time
from typing import Dict
from .headers import SecurityHeaderAnalyzer
from .ssl import SSLAnalyzer
from .technology import TechnologyDetector


class WebSecurityAnalyzer:
    """Analizador completo de seguridad web."""
    
    def __init__(self, url: str):
        self.url = self._normalize_url(url)
        self.timeout = 10
        self.start_time = None
        self.end_time = None
        
    def _normalize_url(self, url: str) -> str:
        """Normaliza la URL."""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return url.rstrip('/')
    
    def analyze(self) -> Dict:
        """Realiza un análisis completo de seguridad."""
        self.start_time = time.time()
        
        results = {
            'url': self.url,
            'headers_analysis': {},
            'ssl_analysis': {},
            'technologies': {},
            'security_score': 0,
            'risk_level': 'UNKNOWN',
            'vulnerabilities': [],
            'recommendations': [],
            'scan_time': 0
        }
        
        try:
            # Análisis de Headers
            header_analyzer = SecurityHeaderAnalyzer(self.url, self.timeout)
            results['headers_analysis'] = header_analyzer.analyze()
            results['vulnerabilities'].extend(header_analyzer.vulnerabilities)
            
            # Análisis de SSL/TLS
            ssl_analyzer = SSLAnalyzer(self.url, self.timeout)
            results['ssl_analysis'] = ssl_analyzer.analyze()
            if 'vulnerabilities' in results['ssl_analysis']:
                results['vulnerabilities'].extend(results['ssl_analysis']['vulnerabilities'])
            
            # Detección de Tecnologías
            tech_detector = TechnologyDetector(self.url, self.timeout)
            results['technologies'] = tech_detector.analyze()
            
            # Calcular score final y recomendaciones
            results['security_score'] = self._calculate_final_score(results)
            results['risk_level'] = self._determine_risk_level(results['security_score'])
            results['recommendations'] = self._generate_recommendations(results)
            
        except Exception as e:
            results['error'] = str(e)
            results['risk_level'] = 'UNKNOWN'
        
        self.end_time = time.time()
        results['scan_time'] = self.end_time - self.start_time
        
        return results
    
    def _calculate_final_score(self, results: Dict) -> float:
        """Calcula el score final de seguridad."""
        score = 0
        weights = 0
        
        # Headers score (40% del total)
        if 'score' in results['headers_analysis']:
            score += results['headers_analysis']['score'] * 0.4
            weights += 0.4
        
        # SSL/TLS score (35% del total)
        if 'score' in results['ssl_analysis']:
            score += results['ssl_analysis']['score'] * 0.35
            weights += 0.35
        
        # Penalidad por vulnerabilidades (25% del total)
        vuln_penalty = min(25, len(results['vulnerabilities']) * 2)
        score += (100 - vuln_penalty) * 0.25
        weights += 0.25
        
        return score / weights if weights > 0 else 0
    
    def _determine_risk_level(self, score: float) -> str:
        """Determina el nivel de riesgo basado en el score."""
        if score >= 85:
            return 'LOW'
        elif score >= 70:
            return 'MEDIUM'
        elif score >= 50:
            return 'HIGH'
        else:
            return 'CRITICAL'
    
    def _generate_recommendations(self, results: Dict) -> list:
        """Genera recomendaciones de seguridad."""
        recommendations = []
        
        # Recomendaciones basadas en headers faltantes
        if 'headers_missing' in results['headers_analysis']:
            missing = results['headers_analysis']['headers_missing']
            for header, info in missing.items():
                if info['importance'] in ['CRITICAL', 'HIGH']:
                    recommendations.append({
                        'priority': 'HIGH',
                        'category': 'Headers',
                        'header': header,
                        'action': f'Implementar header de seguridad: {header}',
                        'description': info['description']
                    })
        
        # Recomendaciones basadas en vulnerabilidades
        for vuln in results['vulnerabilities']:
            if vuln['severity'] in ['CRITICAL', 'HIGH']:
                recommendations.append({
                    'priority': 'HIGH',
                    'category': vuln['type'],
                    'action': f'Resolver: {vuln["description"]}',
                    'severity': vuln['severity']
                })
        
        # Recomendación general de HTTPS
        if not self.url.startswith('https'):
            recommendations.append({
                'priority': 'CRITICAL',
                'category': 'Protocol',
                'action': 'Usar HTTPS en lugar de HTTP',
                'description': 'Todos los sitios web deben usar HTTPS para cifrar la comunicación'
            })
        
        return recommendations
