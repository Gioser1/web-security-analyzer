# Web Security Analyzer 🔒

Una herramienta profesional de análisis de seguridad web construida con Python y Flask. Realiza análisis completos de sitios web para detectar vulnerabilidades, validar configuración de seguridad y generar reportes detallados.

## 📋 Características

- **Análisis de Headers de Seguridad HTTP**: Verifica la implementación de todos los headers de seguridad recomendados
- **Análisis de Certificados SSL/TLS**: Valida la configuración HTTPS y fechas de expiración
- **Detección de Tecnologías**: Identifica frameworks, librerías y versiones en uso
- **Identificación de Vulnerabilidades**: Detecta problemas comunes de seguridad
- **Sistema de Scoring**: Puntuación de 0-100 con clasificación de riesgo
- **Historial de Escaneos**: Mantén registro de todos tus análisis
- **Interfaz Web Intuitiva**: Aplicación moderna y fácil de usar
- **API REST**: Endpoints para integración programática

## 🚀 Instalación Rápida

### Requisitos
- Python 3.8+
- pip o conda

### Pasos

1. **Clonar/descargar el proyecto**
```bash
cd web-security-analyzer
```

2. **Crear entorno virtual**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación**
```bash
python main.py
```

5. **Abrir en navegador**
```
http://localhost:5000
```

## 📁 Estructura del Proyecto

```
web-security-analyzer/
├── app/
│   ├── __init__.py              # Configuración de Flask
│   ├── analyzers/               # Módulos de análisis
│   │   ├── __init__.py
│   │   ├── headers.py           # Análisis de headers HTTP
│   │   ├── ssl.py               # Análisis de SSL/TLS
│   │   └── technology.py        # Detección de tecnologías
│   ├── models/                  # Modelos de base de datos
│   │   ├── __init__.py
│   │   ├── scan.py              # Modelo de resultados de escaneo
│   │   └── report.py            # Modelo de reportes
│   ├── routes/                  # Rutas de la aplicación
│   │   ├── __init__.py
│   │   ├── main.py              # Rutas principales
│   │   └── api.py               # Rutas API
│   ├── templates/               # Templates HTML
│   │   ├── base.html            # Template base
│   │   ├── index.html           # Página principal
│   │   ├── scan.html            # Página de escaneo
│   │   ├── results.html         # Resultados del escaneo
│   │   ├── history.html         # Historial
│   │   └── about.html           # Acerca de
│   └── static/                  # Archivos estáticos (CSS, JS)
├── main.py                      # Punto de entrada
├── requirements.txt             # Dependencias Python
└── README.md                    # Este archivo
```

## 🔧 API REST

### Endpoint de Análisis
```
POST /api/scan
Content-Type: application/json

{
  "url": "ejemplo.com"
}

Response:
{
  "success": true,
  "scan_id": 1,
  "results": {
    "url": "https://ejemplo.com",
    "security_score": 75.5,
    "risk_level": "MEDIUM",
    "headers_analysis": {...},
    "ssl_analysis": {...},
    "technologies": {...},
    "vulnerabilities": [...],
    "recommendations": [...],
    "scan_time": 2.34
  }
}
```

### Obtener Resultados
```
GET /api/results/<scan_id>
```

### Historial
```
GET /api/history?page=1&per_page=20&risk_level=HIGH
```

### Estadísticas
```
GET /api/stats
```

## 📊 Sistema de Puntuación

- **85-100:** LOW (Bajo riesgo) 🟢
- **70-84:** MEDIUM (Riesgo medio) 🟡
- **50-69:** HIGH (Alto riesgo) 🔴
- **0-49:** CRITICAL (Crítico) 🔴🔴

## ⚙️ Configuración

Crea un archivo `.env` en la raíz del proyecto:

```
FLASK_ENV=development
PORT=5000
DATABASE_URL=sqlite:///web_analyzer.db
SECRET_KEY=tu_clave_secreta_aqui
```

## 📌 Ejemplos de Uso

### Escanear un sitio web
1. Haz clic en "Nuevo Escaneo"
2. Ingresa la URL del sitio
3. Espera a que se complete el análisis (2-5 segundos)
4. Revisa los resultados detallados

### Ver historial
- Haz clic en "Historial"
- Filtra por nivel de riesgo si lo deseas
- Haz clic en cualquier resultado para ver detalles

### Usar la API
```python
import requests

response = requests.post('http://localhost:5000/api/scan', json={
    'url': 'github.com'
})

results = response.json()
print(f"Score: {results['results']['security_score']}")
print(f"Riesgo: {results['results']['risk_level']}")
```

## 🛡️ Lo que se Analiza

### Headers de Seguridad
- Strict-Transport-Security
- X-Content-Type-Options
- X-Frame-Options
- Content-Security-Policy
- X-XSS-Protection
- Referrer-Policy
- Permissions-Policy

### SSL/TLS
- Validez del certificado
- Fecha de expiración
- Información del emisor
- Configuración de protocolos

### Tecnologías
- Servidores web
- Frameworks
- Librerías JavaScript
- CMS
- Servicios de Analytics

### Vulnerabilidades
- Headers faltantes
- Información expuesta
- Certificados próximos a expirar
- Configuración insegura

## 📈 Mejoras Futuras

- [ ] Exportar reportes en PDF
- [ ] Análisis de dependencias vulnerables
- [ ] Scanning de vulnerabilidades OWASP
- [ ] Monitoreo automático periódico
- [ ] Autenticación de usuarios
- [ ] Integración con APIs externas (CVSS, NVD)
- [ ] Dashboard con gráficos
- [ ] Webhook notifications
- [ ] Soporte para escaneo de múltiples URLs

## 🐛 Solución de Problemas

### Error: "No se puede conectar al sitio web"
- Verifica que la URL sea válida
- Asegúrate de tener conexión a internet
- Algunos servidores pueden bloquear requests automatizadas

### Base de datos vacía
- La base de datos se crea automáticamente al iniciar la aplicación
- Los scans se guardan cuando se completan exitosamente

### Timeout en el análisis
- Algunos sitios son lentos para responder
- El timeout por defecto es de 10 segundos
- Aumenta el valor en los analizadores si es necesario

## 📜 Licencia

Este proyecto es de código abierto. Úsalo libremente para fines educativos y comerciales.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📧 Contacto

Para reportes de bugs o sugerencias, abre un issue en el proyecto.

---

**Happy Analyzing!** 🔒✨
