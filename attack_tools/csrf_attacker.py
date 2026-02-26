#!/usr/bin/env python3
"""
Script de Ataque Individual - CSRF
Uso: python csrf_attacker.py
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import CSRFAttacker, Colors

if __name__ == '__main__':
    print(f"{Colors.BOLD}CSRF ATTACK TOOL{Colors.END}")
    print("="*60)
    
    attacker = CSRFAttacker()
    results = attacker.run_attack()
    
    print(f"\n{Colors.BOLD}Resultados:{Colors.END}")
    print(f"Vulnerable: {results['vulnerable']}")
    
    if results['payload']:
        print(f"\n{Colors.YELLOW}Payload HTML generado (guardar como .html){Colors.END}")
        print(f"{Colors.BLUE}{results['payload']}{Colors.END}")
        
        # Guardar a archivo
        with open('csrf_payload.html', 'w') as f:
            f.write(results['payload'])
        print(f"\n{Colors.GREEN}✓ Guardado en: csrf_payload.html{Colors.END}")
