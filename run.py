"""
===============================================
FILE: run.py
PURPOSE: Entry point — starts the Flask development server
PROJECT: Task Manager API
AUTHOR: Sebastian Larsen
DATE: 2026-03-03
===============================================
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug=True auto-reloads server on code changes
    app.run(debug=True, port=5000)
