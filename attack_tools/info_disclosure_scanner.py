#!/usr/bin/env python3
"""
Script de Escaneo Individual - Information Disclosure
Uso: python info_disclosure_scanner.py
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import InformationDisclosureScanner, Colors

if __name__ == '__main__':
    print(f"{Colors.BOLD}INFORMATION DISCLOSURE SCANNER{Colors.END}")
    print("="*60)
    
    scanner = InformationDisclosureScanner()
    results = scanner.scan()
    
    print(f"\n{Colors.BOLD}Resultados:{Colors.END}")
    print(f"Secretos Encontrados: {results['secrets_found']}")
    
    if results['vulnerabilities']:
        print(f"\n{Colors.RED}Información Sensible Detectada:{Colors.END}")
        for vuln in results['vulnerabilities']:
            print(f"  - {vuln['type']}: {vuln['value']}")
