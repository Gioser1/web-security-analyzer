# Attack Tools - Herramientas de Pentesting Educativo

Este módulo contiene herramientas para ejecutar ataques de seguridad reales en entornos controlados (localhost).

## Archivos

- `penetration_suite.py` - Suite completa de clases de ataque
- `run_attacks.py` - Menú interactivo principal
- `xss_attacker.py` - Script de ataque XSS
- `sqli_attacker.py` - Script de ataque SQL Injection
- `brute_force_attacker.py` - Script de ataque de fuerza bruta
- `csrf_attacker.py` - Script generador de CSRF
- `header_scanner.py` - Script de escaneo de headers
- `info_disclosure_scanner.py` - Script de búsqueda de secretos

## Uso

### Opción 1: Menú Interactivo
```bash
cd attack_tools
python run_attacks.py
```

### Opción 2: Scripts Individuales
```bash
python xss_attacker.py
python sqli_attacker.py
python brute_force_attacker.py
python csrf_attacker.py
python header_scanner.py
python info_disclosure_scanner.py
```

### Opción 3: Importar en tu código
```python
from attack_tools.penetration_suite import XSSAttacker, SQLInjectionAttacker

xss = XSSAttacker()
results = xss.run_scan()

sqli = SQLInjectionAttacker()
results = sqli.run_scan()
```

## Ataques Disponibles

### 1. XSS (Cross-Site Scripting)
- Inyecta código JavaScript
- Prueba 10+ payloads
- Detecta si es reflejado sin sanitizar

### 2. SQL Injection
- Manipula consultas SQL
- Prueba 10+ payloads
- Detecta intentos de inyección exitosos

### 3. Brute Force
- Ataque de fuerza bruta contra login
- Prueba usuarios y contraseñas
- Simula ataque real con rate limiting

### 4. CSRF
- Genera payloads de falsificación
- Crea formularios ocultos
- Demuestra falta de protección

### 5. Header Scanner
- Escanea headers de seguridad
- Identifica headers faltantes
- Detecta información expuesta (Server, X-Powered-By)

### 6. Information Disclosure
- Busca API keys expuestas
- Detiene credenciales
- Busca IPs internas
- Identifica tokens

## Estructura de Output

```
{
  'vulnerable': True/False,
  'payloads_found': int,
  'working_payloads': [list],
  'score': int,
  'headers_found': [list],
  'credentials_found': [list]
}
```

## Ejemplo Completo

```python
#!/usr/bin/env python3
import requests
from attack_tools.penetration_suite import PenetrationTestSuite

# Ejecutar suite completa
suite = PenetrationTestSuite()
results = suite.run_all_tests()

# Procesar resultados
for attack_type, result in results.items():
    if result.get('vulnerable'):
        print(f"✗ {attack_type}: VULNERABLE")
    else:
        print(f"✓ {attack_type}: SEGURO")
```

## ⚠️ Avisos Legales

1. **Solo Localhost**: No usar contra sitios reales
2. **Con Autorización**: Solo en entornos que controlas
3. **Propósitos Educativos**: No para el crimen cibernético
4. **Responsabilidad Legal**: El usuario es responsable de sus acciones

## Integración con Portafolio

Puedes documentar estos ataques:

```
"Implementé herramientas de pentesting que demuestran:
- Identificación automática de 6+ tipos de vulnerabilidades
- Explotación realista de fallos de seguridad
- Generación de payloads de ataque
- Documentación de cada ataque y remediación"
```

## Tips para Demostración

1. Ejecuta los ataques
2. Muestra outputs exitosos
3. Ve al panel de control y desactiva las vulnerabilidades
4. Ejecuta nuevamente para ver cambios
5. Documenta el antes y después
6. Crea un video walkthrough

---

**Happy Hacking (Ethically)! 🔒🛡️**
