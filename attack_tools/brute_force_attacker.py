#!/usr/bin/env python3
"""
Script de Ataque Individual - Brute Force
Uso: python brute_force_attacker.py [--custom-users] [--custom-passwords]
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import BruteForceAttacker, Colors

if __name__ == '__main__':
    print(f"{Colors.BOLD}BRUTE FORCE ATTACK TOOL{Colors.END}")
    print("="*60)
    
    attacker = BruteForceAttacker()
    
    # Credenciales personalizadas si lo deseas
    custom_users = ['admin', 'root', 'test']
    custom_passwords = ['admin123', '123456', 'password']
    
    results = attacker.run_attack(
        usernames=custom_users,
        passwords=custom_passwords,
        verbose=True
    )
    
    print(f"\n{Colors.BOLD}Resultados:{Colors.END}")
    print(f"Exitoso: {results['successful']}")
    print(f"Credenciales Encontradas: {results['credentials_found']}")
    
    if results['working_credentials']:
        print(f"\n{Colors.GREEN}Credenciales Válidas:{Colors.END}")
        for cred in results['working_credentials']:
            print(f"  - {cred['username']}:{cred['password']}")
