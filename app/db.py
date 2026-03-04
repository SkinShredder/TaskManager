"""
===============================================
FILE: db.py
PURPOSE: Database connection factory for PostgreSQL
PROJECT: Task Manager API
AUTHOR: Sebastian Larsen
DATE: 2026-03-03
===============================================
"""

import os
import psycopg2
from dotenv import load_dotenv

# Load variables from .env into os.environ
load_dotenv()


def get_connection():
    """Open and return a new PostgreSQL connection using .env credentials."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )