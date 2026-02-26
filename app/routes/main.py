"""
Rutas principales de la aplicación.
"""
from flask import Blueprint, render_template, request, jsonify
from app.models.scan import ScanResult
from app.analyzers import WebSecurityAnalyzer
from app import db
import validators

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """Página principal."""
    recent_scans = ScanResult.query.order_by(ScanResult.scan_date.desc()).limit(5).all()
    return render_template('index.html', recent_scans=recent_scans)


@bp.route('/scan')
def scan_page():
    """Página de escaneo."""
    return render_template('scan.html')


@bp.route('/results/<int:scan_id>')
def results(scan_id):
    """Página de resultados."""
    scan = ScanResult.query.get_or_404(scan_id)
    return render_template('results.html', scan=scan)


@bp.route('/history')
def history():
    """Historial de escaneos."""
    page = request.args.get('page', 1, type=int)
    scans = ScanResult.query.order_by(ScanResult.scan_date.desc()).paginate(
        page=page, per_page=20
    )
    return render_template('history.html', scans=scans)


@bp.route('/about')
def about():
    """Página acerca de."""
    return render_template('about.html')
