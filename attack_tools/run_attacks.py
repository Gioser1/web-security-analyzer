#!/usr/bin/env python3
"""
PENETRATION TESTING SUITE - GUÍA DE USO COMPLETA

Este conjunto de herramientas permite ejecutar ataques reales (pentesting) 
en el laboratorio vulnerable local para propósitos educativos.

⚠️ DISCLAIMERS LEGALES:
- Solo usar en entornos autorizados y controlados (localhost)
- No ejecutar contra sitios reales sin autorización explícita
- El usuario es responsable de cumplir leyes locales
- Uso educativo únicamente
"""

import sys
sys.path.insert(0, '.')

from penetration_suite import (
    XSSAttacker, SQLInjectionAttacker, BruteForceAttacker,
    CSRFAttacker, HeaderScanner, InformationDisclosureScanner,
    PenetrationTestSuite, Colors
)


def print_menu():
    """Imprime menú de opciones"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}")
    print("╔" + "═" * 60 + "╗")
    print("║" + " " * 15 + "PENETRATION TEST MENU" + " " * 24 + "║")
    print("╚" + "═" * 60 + "╝")
    print(f"{Colors.END}")
    print("""
1. XSS Cross-Site Scripting Attack
2. SQL Injection Attack
3. Brute Force Login Attack
4. CSRF Attack Generation
5. Security Headers Scanner
6. Information Disclosure Scanner
7. Run All Tests (Complete Suite)
8. Exit

Selecciona una opción (1-8):
    """)


def main():
    """Menú principal interactivo"""
    print(f"{Colors.BOLD}{Colors.RED}")
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║        PENETRATION TESTING SUITE - LOCALHOST ONLY            ║
    ║                                                               ║
    ║  ⚠️  ADVERTENCIA LEGAL:                                       ║
    ║  - Solo para testing en entornos autorizados                ║
    ║  - NO usar contra sitios reales sin permiso                 ║
    ║  - El usuario asume toda responsabilidad legal              ║
    ║                                                               ║
    ║  Continuar = Aceptas los términos                            ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    print(f"{Colors.END}")
    
    confirm = input("¿Entiendes y aceptas los términos? (si/no): ").lower()
    if confirm != 'si':
        print(f"{Colors.YELLOW}Operación cancelada.{Colors.END}")
        return
    
    while True:
        print_menu()
        choice = input("Opción: ").strip()
        
        if choice == '1':
            attacker = XSSAttacker()
            attacker.run_scan()
        
        elif choice == '2':
            attacker = SQLInjectionAttacker()
            attacker.run_scan()
        
        elif choice == '3':
            attacker = BruteForceAttacker()
            attacker.run_attack()
        
        elif choice == '4':
            attacker = CSRFAttacker()
            attacker.run_attack()
        
        elif choice == '5':
            scanner = HeaderScanner()
            scanner.scan()
        
        elif choice == '6':
            scanner = InformationDisclosureScanner()
            scanner.scan()
        
        elif choice == '7':
            suite = PenetrationTestSuite()
            suite.run_all_tests()
        
        elif choice == '8':
            print(f"{Colors.GREEN}Hasta luego!{Colors.END}")
            break
        
        else:
            print(f"{Colors.RED}Opción inválida{Colors.END}")


if __name__ == '__main__':
    main()
