#!/usr/bin/env python3
"""
Web Security Analyzer
Herramienta para análisis de seguridad web
"""

from app import create_app, db
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Crear aplicación
app = create_app(os.getenv('FLASK_ENV', 'development'))


@app.shell_context_processor
def make_shell_context():
    """Contexto para Flask shell."""
    return {'db': db}


@app.before_request
def init_db():
    """Inicializar base de datos si es necesario."""
    try:
        db.create_all()
    except:
        pass


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'
    
    print("=" * 60)
    print("🔒 Web Security Analyzer - Iniciando servidor")
    print("=" * 60)
    print(f"📍 Abre tu navegador en: http://localhost:{port}")
    print("=" * 60)
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug,
        use_reloader=debug
    )
