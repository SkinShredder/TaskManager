"""
===============================================
FILE: __init__.py
PURPOSE: Flask application factory — creates and configures the app
PROJECT: Task Manager API
AUTHOR: Sebastian Larsen
DATE: 2026-03-03
===============================================
"""

from flask import Flask
from app.routes import tasks_bp


def create_app():
    """Create and return the configured Flask application."""
    app = Flask(__name__)

    # Register all task routes
    app.register_blueprint(tasks_bp)

    return app
