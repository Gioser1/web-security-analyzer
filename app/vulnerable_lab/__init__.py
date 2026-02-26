"""
Laboratorio de Aplicación Vulnerable
Contiene ejemplos de vulnerabilidades de seguridad comunes para propósitos educativos
"""

from flask import Blueprint, render_template, request, jsonify, make_response
from datetime import datetime, timedelta
import sqlite3
import os

bp = Blueprint('vulnerable', __name__, url_prefix='/vulnerable')

# Almacenamiento simple de estado de vulnerabilidades (en una app real, usar BD)
VULNERABILITIES_STATE = {
    'missing_headers': True,
    'xss_vulnerable': True,
    'csrf_vulnerable': True,
    'sql_injection': True,
    'exposed_info': True,
    'weak_ssl': True,
}


@bp.route('/')
def vulnerable_home():
    """Página principal del laboratorio vulnerable."""
    return render_template('vulnerable/home.html', vulnerabilities=VULNERABILITIES_STATE)


@bp.route('/control-panel')
def control_panel():
    """Panel de control para activar/desactivar vulnerabilidades."""
    return render_template('vulnerable/control_panel.html', vulnerabilities=VULNERABILITIES_STATE)


@bp.route('/api/toggle-vulnerability', methods=['POST'])
def toggle_vulnerability():
    """Activa/desactiva una vulnerabilidad."""
    data = request.get_json()
    vuln_name = data.get('vulnerability')
    
    if vuln_name in VULNERABILITIES_STATE:
        VULNERABILITIES_STATE[vuln_name] = not VULNERABILITIES_STATE[vuln_name]
        return jsonify({
            'success': True,
            'vulnerability': vuln_name,
            'enabled': VULNERABILITIES_STATE[vuln_name]
        })
    
    return jsonify({'error': 'Vulnerabilidad no encontrada'}), 404


# ============================================================
# VULNERABILIDADES DEMOSTRABLES
# ============================================================

@bp.route('/missing-headers')
def missing_headers():
    """Página sin headers de seguridad (vulnerable si está activado)."""
    response = make_response(render_template('vulnerable/missing_headers.html'))
    
    if not VULNERABILITIES_STATE['missing_headers']:
        # Agregar headers de seguridad si está desactivado
        response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['Content-Security-Policy'] = "default-src 'self'"
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    else:
        # Si está activo, exponer información del servidor
        response.headers['Server'] = 'Apache/2.4.41 (Ubuntu) OpenSSL/1.1.1'
        response.headers['X-Powered-By'] = 'PHP/7.4.3'
    
    return response


@bp.route('/xss-vulnerable')
def xss_vulnerable():
    """Página vulnerable a XSS (Cross-Site Scripting)."""
    search_query = request.args.get('q', '')
    
    response_html = render_template(
        'vulnerable/xss.html',
        query=search_query,
        vulnerable=VULNERABILITIES_STATE['xss_vulnerable']
    )
    
    response = make_response(response_html)
    return response


@bp.route('/user-profile')
def user_profile():
    """Página que muestra información de usuario (vulnerable a CSRF e inyección)."""
    user_id = request.args.get('id', '1')
    
    # Simulación de BD vulnerable a SQL injection
    if VULNERABILITIES_STATE['sql_injection']:
        # VULNERABLE: SQL injection sin validación
        # En realidad no ejecutamos SQL, solo demostramos la vulnerabilidad
        users_data = {
            '1': {'name': 'admin', 'email': 'admin@example.com', 'role': 'Administrator'},
            '2': {'name': 'user', 'email': 'user@example.com', 'role': 'User'},
            "1' OR '1'='1": {'name': 'Injected Query!', 'email': 'This shows SQL injection', 'role': 'Hacker'}
        }
    else:
        # SEGURO: Validación de entrada
        try:
            user_id = int(user_id)
            users_data = {
                1: {'name': 'admin', 'email': 'admin@example.com', 'role': 'Administrator'},
                2: {'name': 'user', 'email': 'user@example.com', 'role': 'User'}
            }
        except:
            return "ID de usuario inválido", 400
    
    user = users_data.get(user_id, {'name': 'Unknown', 'email': 'N/A', 'role': 'N/A'})
    
    return render_template('vulnerable/user_profile.html', user=user, vulnerable=VULNERABILITIES_STATE['sql_injection'])


@bp.route('/exposed-info')
def exposed_info():
    """Página que expone información sensible si está vulnerable."""
    if VULNERABILITIES_STATE['exposed_info']:
        # Exponer información sensible
        sensitive_info = {
            'api_keys': [
                'sk_live_51234567890abcdef',
                'pk_test_9876543210fedcba'
            ],
            'database_config': {
                'host': 'db.internal.company.com',
                'user': 'admin',
                'password': 'SuperSecret123!'
            },
            'internal_ips': [
                '192.168.1.100',
                '10.0.0.5',
                '172.16.0.1'
            ]
        }
        return render_template('vulnerable/exposed_info.html', sensitive_info=sensitive_info, vulnerable=True)
    else:
        return render_template('vulnerable/exposed_info.html', sensitive_info=None, vulnerable=False)


@bp.route('/weak-password')
def weak_password_demo():
    """Demostración de validación débil de contraseñas."""
    return render_template('vulnerable/weak_password.html', vulnerable=VULNERABILITIES_STATE['xss_vulnerable'])


@bp.route('/api/login', methods=['POST'])
def api_login():
    """Endpoint vulnerable a fuerza bruta sin protección."""
    username = request.json.get('username', '')
    password = request.json.get('password', '')
    
    # Sin rate limiting (vulnerable a fuerza bruta)
    # Sin check de intentos fallidos
    valid_users = {
        'admin': 'admin123',
        'user': 'password'
    }
    
    if valid_users.get(username) == password:
        return jsonify({
            'success': True,
            'token': 'fake_jwt_token_12345',
            'message': 'Autenticación exitosa'
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Usuario o contraseña inválidos'
        }), 401


@bp.route('/api/comment', methods=['POST'])
def post_comment():
    """Endpoint vulnerable a CSRF e inyección XSS en comentarios."""
    comment = request.form.get('comment', '')
    
    # Sin validación CSRF token
    # Almacenamiento de comentario sin sanitizar
    return jsonify({
        'success': True,
        'comment': comment,
        'vulnerability': 'CSRF + XSS' if VULNERABILITIES_STATE['csrf_vulnerable'] else 'Protegido'
    })
