#!/usr/bin/env python3
"""
Script de Ataque Individual - XSS
Uso: python xss_attacker.py
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import XSSAttacker, Colors

if __name__ == '__main__':
    print(f"{Colors.BOLD}XSS ATTACK TOOL{Colors.END}")
    print("="*60)
    
    attacker = XSSAttacker()
    results = attacker.run_scan(verbose=True)
    
    print(f"\n{Colors.BOLD}Resultados:{Colors.END}")
    print(f"Vulnerable: {results['vulnerable']}")
    print(f"Payloads Exitosos: {results['payloads_found']}")
    
    if results['working_payloads']:
        print(f"\n{Colors.GREEN}Payloads que Funcionan:{Colors.END}")
        for payload in results['working_payloads']:
            print(f"  - {payload}")
