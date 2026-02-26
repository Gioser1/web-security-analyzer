#!/usr/bin/env python3
"""
Script de Ataque Individual - SQL Injection
Uso: python sqli_attacker.py
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import SQLInjectionAttacker, Colors

if __name__ == '__main__':
    print(f"{Colors.BOLD}SQL INJECTION ATTACK TOOL{Colors.END}")
    print("="*60)
    
    attacker = SQLInjectionAttacker()
    results = attacker.run_scan(verbose=True)
    
    print(f"\n{Colors.BOLD}Resultados:{Colors.END}")
    print(f"Vulnerable: {results['vulnerable']}")
    print(f"Payloads Exitosos: {results['payloads_found']}")
    
    if results['working_payloads']:
        print(f"\n{Colors.GREEN}Payloads que Funcionan:{Colors.END}")
        for payload in results['working_payloads']:
            print(f"  - {payload}")
