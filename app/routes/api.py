"""
Rutas API para análisis.
"""
from flask import Blueprint, request, jsonify
from app.models.scan import ScanResult
from app.analyzers import WebSecurityAnalyzer
from app import db
import validators
import time

bp = Blueprint('api', __name__, url_prefix='/api')


@bp.route('/scan', methods=['POST'])
def start_scan():
    """Inicia un análisis de seguridad."""
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400
    
    url = data.get('url').strip()
    
    # Validar URL
    if not validators.url(url) and not validators.url('http://' + url):
        return jsonify({'error': 'Invalid URL format'}), 400
    
    # Normalizar URL
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    try:
        # Realizar análisis
        analyzer = WebSecurityAnalyzer(url)
        results = analyzer.analyze()
        
        # Guardar en base de datos
        scan = ScanResult(
            url=url,
            status_code=200,
            ssl_grade=results['ssl_analysis'].get('grade', 'N/A'),
            security_score=round(results['security_score'], 2),
            risk_level=results['risk_level'],
            headers_analysis=results['headers_analysis'],
            ssl_analysis=results['ssl_analysis'],
            technologies=results['technologies'],
            vulnerabilities=results['vulnerabilities'],
            recommendations=results['recommendations'],
            scan_time=results['scan_time']
        )
        
        db.session.add(scan)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'scan_id': scan.id,
            'results': scan.to_dict()
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/results/<int:scan_id>', methods=['GET'])
def get_results(scan_id):
    """Obtiene resultados de un escaneo."""
    scan = ScanResult.query.get_or_404(scan_id)
    return jsonify(scan.to_dict()), 200


@bp.route('/history', methods=['GET'])
def get_history():
    """Obtiene historial de escaneos."""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    risk_level = request.args.get('risk_level', None, type=str)
    
    query = ScanResult.query
    
    if risk_level:
        query = query.filter_by(risk_level=risk_level)
    
    scans = query.order_by(ScanResult.scan_date.desc()).paginate(
        page=page, per_page=per_page
    )
    
    return jsonify({
        'total': scans.total,
        'pages': scans.pages,
        'current_page': page,
        'per_page': per_page,
        'items': [scan.to_dict() for scan in scans.items]
    }), 200


@bp.route('/stats', methods=['GET'])
def get_stats():
    """Obtiene estadísticas de escaneos."""
    total_scans = ScanResult.query.count()
    
    risk_counts = {
        'LOW': ScanResult.query.filter_by(risk_level='LOW').count(),
        'MEDIUM': ScanResult.query.filter_by(risk_level='MEDIUM').count(),
        'HIGH': ScanResult.query.filter_by(risk_level='HIGH').count(),
        'CRITICAL': ScanResult.query.filter_by(risk_level='CRITICAL').count(),
    }
    
    avg_score = db.session.query(db.func.avg(ScanResult.security_score)).scalar() or 0
    
    return jsonify({
        'total_scans': total_scans,
        'risk_distribution': risk_counts,
        'average_security_score': round(avg_score, 2)
    }), 200
