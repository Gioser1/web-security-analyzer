# 🧪 Web Security Analyzer - Laboratorio Vulnerable

## Descripción

Un entorno de pruebas controlado con vulnerabilidades **intencionales** para demostración y educación en seguridad web. Aprende identificando y remediando vulnerabilidades comunes.

## ✨ Características

### Vulnerabilidades Demostrables

1. **Headers de Seguridad Faltantes**
   - Demuestra la falta de headers HTTP críticos
   - Aprende: Strict-Transport-Security, X-Frame-Options, CSP, etc.
   - URL: `/vulnerable/missing-headers`

2. **Inyección XSS (Cross-Site Scripting)**
   - Ejecuta código JavaScript malicioso
   - Aprende: Sanitización, escapado, Content Security Policy
   - URL: `/vulnerable/xss-vulnerable?q=<script>alert(1)</script>`

3. **Inyección SQL**
   - Manipulación de consultas a base de datos
   - Aprende: Prepared Statements, validación de entrada
   - URL: `/vulnerable/user-profile?id=1' OR '1'='1`

4. **CSRF (Cross-Site Request Forgery)**
   - Acciones no autorizadas desde otro sitio
   - Aprende: CSRF tokens, SameSite cookies
   - URL: `/vulnerable/weak-password`

5. **Exposición de Información Sensible**
   - API keys, credenciales, IPs internas expuestas
   - Aprende: Variables de entorno, Vault, secretos management
   - URL: `/vulnerable/exposed-info`

6. **Validación Débil de Formularios**
   - Sin rate limiting, sin protección contra fuerza bruta
   - Aprende: Hashing, rate limiting, bloqueo temporal
   - URL: `/vulnerable/weak-password`

## 🚀 Cómo Usar

### 1. Acceder al Laboratorio
- Navega a `http://localhost:5000/vulnerable`
- O haz clic en **"Lab"** en la navegación principal

### 2. Panel de Control
- Ve a `/vulnerable/control-panel`
- Activa/desactiva vulnerabilidades dinámicamente
- Observa cómo cambian los resultados del escaneo

### 3. Workflow Típico

```
1. Visita una demostración vulnerable
   ↓
2. Abre DevTools (F12) - Inspecciona headers, código, etc.
   ↓
3. Intenta explotar la vulnerabilidad (XSS, SQL Injection, etc.)
   ↓
4. Escanea la URL vulnerable con el Web Security Analyzer
   ↓
5. Ve cómo se detecta en los resultados
   ↓
6. Desactiva la vulnerabilidad en el panel de control
   ↓
7. Escanea nuevamente y compara resultados
   ↓
8. Lee las recomendaciones de remediación
```

## 📝 Payloads de Prueba

### XSS
```html
<script>alert('XSS')</script>
<img src=x onerror=alert('XSS')>
<svg onload=alert('XSS')>
'><script>alert(document.cookie)</script>
```

### SQL Injection
```sql
1' OR '1'='1
1'; DROP TABLE users; --
1' UNION SELECT NULL, username, password FROM users--
' OR 1=1 --
admin' --
```

### CSRF
```html
<form action="http://localhost:5000/vulnerable/api/comment" method="POST">
    <input type="hidden" name="comment" value="Hacked!">
    <input type="submit">
</form>
<!-- Auto-submit -->
<script>document.forms[0].submit();</script>
```

## 🔐 Remediaciones Implementadas

### Archivos Relevantes
- `app/vulnerable_lab/__init__.py` - Lógica principal
- `app/templates/vulnerable/**` - Demostraciones interactivas

### Cómo Cambiar de Vulnerable a Seguro

En código:

```python
# VULNERABLE
response = make_response(html)
# (Sin headers de seguridad)

# SEGURO
response = make_response(html)
response.headers['Strict-Transport-Security'] = 'max-age=31536000'
response.headers['X-Content-Type-Options'] = 'nosniff'
response.headers['X-Frame-Options'] = 'DENY'
response.headers['Content-Security-Policy'] = "default-src 'self'"
```

## 📊 Integración con Scanner

El laboratorio funciona perfectamente con el scanner principal:

### Pasos
1. Ve a "Nuevo Escaneo"
2. Ingresa: `localhost:5000/vulnerable`
3. El scanner detectará:
   - Headers faltantes ❌
   - Vulnerabilidades XSS ⚠️
   - Información sensible expuesta 🔓
   - Configuración insegura ⚙️

### Comparación Antes/Después
```
ANTES (Vulnerable):
- Score: 25/100
- Risk: CRITICAL
- Issues: 15+

DESPUÉS (Remediado):
- Score: 85/100
- Risk: LOW
- Issues: 0-2
```

## ⚠️ Disclaimers Importantes

1. **Solo para educación** - Uso en entorno local únicamente
2. **No usar contra sitios reales** - Sin autorización es ilegal
3. **Fines demostradores** - No para producción
4. **Responsabilidad legal** - El usuario es responsable de sus acciones

## 🎓 Casos de Uso en Portafolio

### Documentación
- Capturas de pantalla del laboratorio
- Demostración de detección
- Antes y después de remediación
- Video walkthrough

### Demostraciones
```
"En este proyecto, implementé un laboratorio de 
seguridad con 6 vulnerabilidades demostrables. 
Cada una es detectable por el scanner que 
desarrollé, lo que permite demostrar:

1. Identificación automática de problemas
2. Recomendaciones específicas de remediación
3. Validación de fixes aplicados
4. Comprensión profunda de vulnerabilidades"
```

### GitHub Portfolio
- Link directo: `http://localhost:5000/vulnerable`
- Muestra dominio de seguridad web
- Código educativo y comentado
- Remediaciones claras

## 🔧 Extensiones Posibles

Ideas para mejoras:

- [ ] Agregar más tipos de vulnerabilidades
- [ ] Webhook notifications para cambios
- [ ] Logs de detección en BD
- [ ] Reportes automatizados
- [ ] Integración con OWASP Top 10
- [ ] Escaneo programado
- [ ] API para automatización
- [ ] Dashboard analítico

## 📚 Recursos Recomendados

- OWASP Top 10: https://owasp.org/Top10/
- CWE (Common Weakness Enumeration): https://cwe.mitre.org/
- CVSS (Severity Rating): https://www.first.org/cvss/
- Flask Security: https://flask-security.readthedocs.io/

## 💡 Tips de Portafolio

1. **Documentación Clara**: Explica cada vulnerabilidad
2. **Remediaciones Reales**: Muestra código seguro
3. **Demostraciones Visuales**: Evidencia de detección
4. **Pedagogía**: Enseña mientras demuestras
5. **Responsabilidad**: Warnings de seguridad claros

---

**Happy Learning! 🔒📚**
