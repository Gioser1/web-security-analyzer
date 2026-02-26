from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()


def create_app(config_name='development'):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    # Configuration
    if config_name == 'production':
        app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///web_analyzer.db')
        app.config['DEBUG'] = False
    else:
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///web_analyzer.db'
        app.config['DEBUG'] = True
    
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
    
    # Initialize extensions
    db.init_app(app)
    
    # Register blueprints
    from app.routes import main, api
    from app.vulnerable_lab import bp as vulnerable_bp
    app.register_blueprint(main.bp)
    app.register_blueprint(api.bp)
    app.register_blueprint(vulnerable_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app
