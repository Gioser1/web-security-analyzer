#!/usr/bin/env python3
"""
Script de Escaneo Individual - Headers de Seguridad
Uso: python header_scanner.py
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import HeaderScanner, Colors

if __name__ == '__main__':
    print(f"{Colors.BOLD}HEADER SECURITY SCANNER{Colors.END}")
    print("="*60)
    
    scanner = HeaderScanner()
    results = scanner.scan()
    
    print(f"\n{Colors.BOLD}Resultados:{Colors.END}")
    print(f"Headers Faltantes: {results['missing_headers']}")
    print(f"Score: {results['score']}/100")
    
    if results['headers_found']:
        print(f"\n{Colors.RED}Headers Críticos Faltantes:{Colors.END}")
        for header_info in results['headers_found']:
            print(f"  - {header_info['header']} ({header_info['description']})")
