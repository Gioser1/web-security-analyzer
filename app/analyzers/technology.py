"""
Módulo para detectar tecnologías usadas en el sitio web.
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, List
import re


class TechnologyDetector:
    """Detecta las tecnologías usadas en un sitio web."""
    
    TECHNOLOGY_PATTERNS = {
        'wordpress': [r'wp-content', r'wp-includes', r'wp-admin'],
        'joomla': [r'components/com_', r'joomla'],
        'drupal': [r'drupal', r'sites/all', r'/sites/' ],
        'magento': [r'magentocommerce', r'magento.log'],
        'react': [r'react', r'reactjs'],
        'angular': [r'angular', r'ng-'],
        'vue': [r'vue\.js', r'v-if'],
        'bootstrap': [r'bootstrap\.css', r'bootstrap\.js'],
        'jquery': [r'jquery', r'jquery\.js'],
        'google_analytics': [r'google-analytics', r'googleanalytics', r'_gaq'],
    }
    
    def __init__(self, url: str, timeout: int = 10):
        self.url = url
        self.timeout = timeout
        self.technologies = []
        self.frameworks = []
        self.analytics = []
        self.libraries = []
        
    def analyze(self) -> Dict:
        """Realiza la detección de tecnologías."""
        try:
            response = requests.get(
                self.url,
                timeout=self.timeout,
                verify=False
            )
            
            if response.status_code == 200:
                self._detect_from_response(response)
                self._detect_from_headers(response.headers)
            
            return {
                'technologies': self.technologies,
                'frameworks': self.frameworks,
                'analytics': self.analytics,
                'libraries': self.libraries,
                'total_detected': len(self.technologies),
            }
        except Exception as e:
            return {'error': str(e)}
    
    def _detect_from_response(self, response: requests.Response):
        """Detecta tecnologías del contenido HTML."""
        try:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Buscar meta tags
            meta_tags = soup.find_all('meta')
            for meta in meta_tags:
                content = meta.get('content', '').lower()
                name = meta.get('name', '').lower()
                
                if 'generator' in name:
                    self.technologies.append({
                        'name': content.split()[0],
                        'type': 'Generator',
                        'detection_method': 'Meta Tag'
                    })
            
            # Buscar scripts
            scripts = soup.find_all('script', src=True)
            for script in scripts:
                src = script.get('src', '').lower()
                
                for tech, patterns in self.TECHNOLOGY_PATTERNS.items():
                    for pattern in patterns:
                        if re.search(pattern, src):
                            tech_info = {
                                'name': tech.replace('_', ' ').title(),
                                'type': 'Library/Framework',
                                'detection_method': 'Script Tag'
                            }
                            if tech_info not in self.technologies:
                                self.technologies.append(tech_info)
            
            # Buscar stylesheets
            links = soup.find_all('link', rel='stylesheet')
            for link in links:
                href = link.get('href', '').lower()
                
                for tech, patterns in self.TECHNOLOGY_PATTERNS.items():
                    for pattern in patterns:
                        if re.search(pattern, href):
                            tech_info = {
                                'name': tech.replace('_', ' ').title(),
                                'type': 'Library/Framework',
                                'detection_method': 'Stylesheet Link'
                            }
                            if tech_info not in self.technologies:
                                self.technologies.append(tech_info)
        
        except:
            pass
    
    def _detect_from_headers(self, headers: Dict):
        """Detecta tecnologías de los headers HTTP."""
        if 'Server' in headers:
            server = headers['Server']
            self.frameworks.append({
                'name': server.split('/')[0],
                'version': server.split('/')[1] if '/' in server else 'Unknown',
                'type': 'Web Server'
            })
        
        if 'X-Powered-By' in headers:
            powered = headers['X-Powered-By']
            self.frameworks.append({
                'name': powered.split('/')[0],
                'type': 'Backend Framework'
            })
