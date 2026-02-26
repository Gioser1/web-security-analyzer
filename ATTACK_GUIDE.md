# 🔨 GUÍA COMPLETA DE ATAQUES - PENTESTING EDUCATIVO

## Antes de Empezar

⚠️ **AVISOS LEGALES:**
- Solo usar en **localhost** en tu máquina personal
- No atacar sitios reales sin **autorización explícita** escrita
- Esto es un delito en la mayoría de jurisdicciones
- El usuario asume **toda responsabilidad legal**
- Uso **educativo únicamente**

---

## 🚀 Cómo Iniciar

### Paso 1: Asegúrate que el servidor está ejecutándose
```bash
cd web-security-analyzer
python main.py
# Deberías ver: 📍 Abre tu navegador en: http://localhost:5000
```

### Paso 2: Abre otra terminal y navega a attack_tools
```bash
cd web-security-analyzer/attack_tools
```

### Paso 3: Ejecuta los ataques
```bash
python run_attacks.py  # Menú interactivo
# O en otra terminal:
python xss_attacker.py
python sqli_attacker.py
python brute_force_attacker.py
# etc...
```

---

## 🎯 ATAQUE 1: XSS (Cross-Site Scripting)

### ¿Qué es?
Inyectar código JavaScript que se ejecuta en el navegador de otros usuarios.

### Cómo lo hace el script:
1. Toma una lista de payloads XSS
2. Los envía como parámetro `?q=<payload>`
3. Verifica si el payload aparece sin sanitizar en la respuesta
4. Si aparece, el sitio es vulnerable

### Payloads que prueba:
```javascript
<script>alert('XSS')</script>
<img src=x onerror=alert('XSS')>
<svg onload=alert('XSS')>
```

### Ejecución:
```bash
python xss_attacker.py

# Output:
# === XSS ATTACK SCAN ===
# Target: http://localhost:5000/vulnerable/xss-vulnerable
# 
# ✓ PAYLOAD DÉBIL: <script>alert('XSS')</script>
# ✓ PAYLOAD DÉBIL: <img src=x onerror=alert('XSS')>
```

### Verificación Manual:
1. Abre: `http://localhost:5000/vulnerable/xss-vulnerable?q=<script>alert(1)</script>`
2. Abre DevTools (F12)
3. Verás el script ejecutándose (alerta)

### Remediación:
```python
# ❌ VULNERABLE
{{ query | safe }}

# ✅ SEGURO
{{ query | escape }}
# O en Flask:
from flask import escape
safe_query = escape(query)
```

---

## 🔓 ATAQUE 2: SQL INJECTION

### ¿Qué es?
Manipular las consultas SQL para acceder a datos no autorizados.

### Cómo lo hace el script:
1. Envía payloads SQL en el parámetro `?id=`
2. Busca indicadores de éxito (errores SQL, datos inesperados)
3. Detecta si la inyección fue exitosa

### Payloads que prueba:
```sql
1' OR '1'='1              -- Siempre verdadero
'; DROP TABLE users; --   -- Ejercicio educativo
1' UNION SELECT...        -- Extracción de datos
```

### Ejecución:
```bash
python sqli_attacker.py

# Output:
# === SQL INJECTION ATTACK SCAN ===
# [1] Probando: 1' OR '1'='1
# ✓ SQL INJECTION: Respuesta anormal detectada
```

### Verificación Manual:
1. Abre: `http://localhost:5000/vulnerable/user-profile?id=1' OR '1'='1`
2. Observa cómo muestra información inesperada
3. Compara con: `http://localhost:5000/vulnerable/user-profile?id=1` (normal)

### Remediación:
```python
# ❌ VULNERABLE
user = db.execute(f"SELECT * FROM users WHERE id = {user_id}")

# ✅ SEGURO (Prepared Statements)
user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,))

# O con ORM:
user = User.query.get(user_id)
```

---

## 🔑 ATAQUE 3: BRUTE FORCE

### ¿Qué es?
Probar múltiples combinaciones de usuario/contraseña automáticamente.

### Cómo lo hace el script:
1. Toma lista de usuarios comunes
2. Toma lista de contraseñas comunes
3. Intenta cada combinación (5 × 12 = 60 intentos)
4. Sin rate limiting, se prueba todo en segundos

### Usuarios a probar:
```
admin, root, test, guest, user, administrator
```

### Contraseñas a probar:
```
password, admin123, 123456, password123, qwerty, abc123
```

### Ejecución:
```bash
python brute_force_attacker.py

# Output:
# === BRUTE FORCE ATTACK ===
# [1] Probando admin:password... ✗
# [2] Probando admin:admin123... ✓ LOGIN EXITOSO: admin:admin123
# [3] Probando admin:123456... ✗
```

### Verificación Manual:
```bash
# Prueba credenciales directamente
curl -X POST http://localhost:5000/vulnerable/api/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Respuesta (exitosa):
# {"success": true, "token": "fake_jwt_token_12345"}
```

### Remediación:
```python
from flask_limiter import Limiter

limiter = Limiter(app)

@app.route('/api/login', methods=['POST'])
@limiter.limit("5 per minute")  # Max 5 intentos por minuto
def login():
    # Hashear contraseñas
    from werkzeug.security import check_password_hash
    if check_password_hash(stored_hash, password):
        return jsonify({'success': True})
```

---

## 🔄 ATAQUE 4: CSRF (Cross-Site Request Forgery)

### ¿Qué es?
Hacer que un usuario ejecute acciones sin querer desde otro sitio.

### Cómo lo hace el script:
1. Crea un formulario HTML oculto
2. El formulario POST a la acción vulnerable (sin token CSRF)
3. Se auto-envía cuando alguien abre la página

### Ejecución:
```bash
python csrf_attacker.py

# Output:
# === CSRF ATTACK ===
# Target: http://localhost:5000/vulnerable/api/comment
# 
# ✓ CSRF EXITOSO: Comentario publicado sin protección
# 
# Payload HTML generado (guardar como csrf_payload.html):
# <html>
# <body onload="document.forms[0].submit()">
#   <form method="POST" action="...">
#     <input type="hidden" name="comment" value="Hacked by CSRF!">
#   </form>
# </html>
```

### Verificación Manual:
1. Abre el HTML generado en tu navegador
2. Se enviará automáticamente el comentario
3. Visualiza el resultado

### Remediación:
```python
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect(app)

@app.route('/api/comment', methods=['POST'])
@csrf.protect
def post_comment():
    # Ahora requiere token CSRF válido
    return jsonify({'success': True})
```

---

## 🔐 ATAQUE 5: HEADER SCANNING

### ¿Qué es?
Verificar qué headers de seguridad faltan en un sitio.

### Cómo lo hace el script:
1. Hace una solicitud HEAD
2. Verifica si están presentes estos headers:
   - `Strict-Transport-Security`
   - `X-Content-Type-Options`
   - `X-Frame-Options`
   - `Content-Security-Policy`
   - Etc.
3. Reporta los faltantes

### Ejecución:
```bash
python header_scanner.py

# Output:
# === HEADER SECURITY SCAN ===
# Target: http://localhost:5000/vulnerable/missing-headers
# 
# ✗ FALTANTE: Strict-Transport-Security
# ✗ FALTANTE: X-Content-Type-Options
# Headers que Revelan Información:
# ⚠ Server: Apache/2.4.41 (Ubuntu) OpenSSL/1.1.1
# ⚠ X-Powered-By: PHP/7.4.3
```

### Verificación Manual:
```bash
curl -I http://localhost:5000/vulnerable/missing-headers

# Output (algunos headers):
# Server: Apache/2.4.41
# X-Powered-By: PHP/7.4.3
# (Sin headers de seguridad)
```

### Remediación:
```python
@app.after_request
def set_security_headers(response):
    response.headers['Strict-Transport-Security'] = 'max-age=31536000'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    # Ocultar información del servidor
    response.headers.pop('Server', None)
    response.headers.pop('X-Powered-By', None)
    return response
```

---

## 📋 ATAQUE 6: INFORMATION DISCLOSURE

### ¿Qué es?
Encontrar información sensible expuesta públicamente.

### Cómo lo hace el script:
1. Descarga la página
2. Busca patrones regex:
   - API keys: `sk_live_*`, `pk_test_*`
   - AWS: `AKIA*`
   - Contraseñas: `password=...`
   - IPs internas: `192.168.*`, `10.0.*`
   - Tokens GitHub: `gh*`
3. Reporta lo encontrado

### Ejecución:
```bash
python info_disclosure_scanner.py

# Output:
# === INFORMATION DISCLOSURE SCAN ===
# Target: http://localhost:5000/vulnerable/exposed-info
# 
# ⚠ API_KEY ENCONTRADO: sk_live_51234567890abcdef
# ⚠ DATABASE ENCONTRADO: password=SuperSecret123!
# ⚠ IP ENCONTRADO: 192.168.1.100
# !!! INFORMACIÓN SENSIBLE DETECTADA !!!
```

### Busca Manual:
1. Abre: `http://localhost:5000/vulnerable/exposed-info`
2. Abre DevTools (F12)
3. Busca (Ctrl+F): `sk_` o `password` o `192.`

### Remediación:
```python
# ❌ VULNERABLE
return render_template('config.html', 
    db_password='SuperSecret123!',  # ❌ NO HAGAS ESTO
    api_key='sk_live_...'           # ❌ NO HAGAS ESTO
)

# ✅ SEGURO
import os
from dotenv import load_dotenv

load_dotenv()  # Cargar de variables de entorno
db_password = os.getenv('DB_PASSWORD')
api_key = os.getenv('API_KEY')

# Nunca enviar al HTML
return render_template('config.html')
```

---

## 📊 ATAQUE COMPLETO (SUITE)

Ejecuta todos los ataques de una vez:

```bash
python run_attacks.py

# Selecciona opción 7: "Run All Tests"

# Output esperado:
# === XSS ===
# ✓ XSS: 3 payloads exitosos
# 
# === SQL INJECTION ===
# ✓ SQL Injection: 2 payloads exitosos
# 
# === BRUTE FORCE ===
# ✓ Brute Force: 1 credenciales encontrada
# 
# === CSRF ===
# ✓ CSRF: Vulnerable
# 
# === HEADERS ===
# ✓ Headers: 6 headers críticos faltantes
# 
# === INFO DISCLOSURE ===
# ✓ Info Disclosure: 3 secretos expuestos
# 
# SUMMARY:
# Total de Vulnerabilidades: 6/6
```

---

## 📈 WORKFLOW COMPLETO PARA PORTAFOLIO

### Paso 1: ANTES (Vulnerable)
```bash
# Terminal 1: Servidor ejecutándose
python main.py

# Terminal 2: Ejecutar todos los ataques
cd attack_tools
python run_attacks.py
# Selecciona: 7

# Captura pantalla del output
```

### Paso 2: Ir al Panel de Control
```
http://localhost:5000/vulnerable/control-panel
```

### Paso 3: Desactivar Vulnerabilidades
- Desactiva todas con los botones

### Paso 4: DESPUÉS (Seguro)
```bash
cd attack_tools
python run_attacks.py
# Selecciona: 7

# Captura pantalla: Sin vulnerabilidades
# Output esperado: "No se encontraron vulnerabilidades"
```

### Paso 5: Documentación
```
Crea un documento/video mostrando:
1. Ataque exitoso en sitio vulnerable
2. Payloads que funcionan
3. Desactivación de vulnerabilidades
4. Como el sitio se vuelve seguro
5. Explicación de cada remediación
```

---

## 🎓 Puntos para Portafolio

```
"En este proyecto de seguridad web, desarrollé:

1. Suite de Pentesting Completa
   - 6 tipos de ataques automatizados
   - 50+ payloads de prueba
   - Detección automática de vulnerabilidades

2. Laboratorio Vulnerable Intencional
   - 6 vulnerabilidades demostrables
   - Sitio de pruebas seguro en localhost
   - Panel de control para activar/desactivar

3. Demostración Realista
   - Ataques XSS exitosos
   - Inyecciones SQL funcionales
   - Bruteforce contra login
   - Generación de payloads CSRF
   - Escaneo de headers
   - Discovery de secretos

4. Documentación Completa
   - Guía paso a paso
   - Explicación de cada ataque
   - Remediaciones en código real
   - Video walkthrough (10-15 min)

5. Valor Educativo
   - Entender cómo funcionan los ataques
   - Saber cómo defenderlos
   - Código de pentesting profesional
   - Best practices de seguridad"
```

---

## ⚠️ Preguntas Frecuentes

**P: ¿Es ilegal?**
R: No, si es en entornos que controlas (localhost). Es ilegal contra sitios reales.

**P: ¿Puedo usar esto en producción?**
R: No. Solo para testing local. Es educativo.

**P: ¿Cómo demuestro esto en entrevistas?**
R: Muestra el código, la ejecuto en vivo en vagrant/docker, capturas de pantalla.

**P: ¿Qué si me preguntan sobre ética?**
R: "Siempre trabajo en entornos autorizados. Es ilegal atacar sin permiso".

---

## 🔗 Recursos Adicionales

- OWASP Top 10: https://owasp.org/Top10/
- Payloads de Ataque: https://owasp.org/www-community/attacks/
- HackTheBox: https://www.hackthebox.com/
- TryHackMe: https://tryhackme.com/

---

**Happy Hacking (Ethically)! 🔒🛡️**

Recuerda: *"El conocimiento es poder, pero con gran poder viene gran responsabilidad."*
