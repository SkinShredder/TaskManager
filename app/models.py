"""
===============================================
FILE: models.py
PURPOSE: All database queries for tasks (Data Access Layer)
PROJECT: Task Manager API
AUTHOR: Sebastian Larsen
DATE: 2026-03-03
===============================================
"""

from app.db import get_connection


def row_to_dict(row, cursor) -> dict:
    """Convert a database row tuple into a named dictionary using column names."""
    columns = [desc[0] for desc in cursor.description]
    return dict(zip(columns, row))


# --- READ ---

def get_all_tasks(category: str = None, priority: str = None) -> list:
    """Return all tasks, with optional filters for category and priority."""
    conn = get_connection()
    cur = conn.cursor()

    # Build query dynamically based on which filters are provided
    query = "SELECT * FROM tasks WHERE TRUE"
    params = []

    if category:
        query += " AND category = %s"
        params.append(category)

    if priority:
        query += " AND priority = %s"
        params.append(priority)

    query += " ORDER BY created_at DESC"

    cur.execute(query, params)
    rows = cur.fetchall()
    result = [row_to_dict(row, cur) for row in rows]

    cur.close()
    conn.close()
    return result


def get_overdue_tasks() -> list:
    """Return all incomplete tasks whose due_date has passed."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT * FROM tasks
        WHERE completed = FALSE
        AND due_date IS NOT NULL
        AND due_date < NOW()
        ORDER BY due_date ASC
        """
    )
    rows = cur.fetchall()
    result = [row_to_dict(row, cur) for row in rows]

    cur.close()
    conn.close()
    return result


def get_task_by_id(task_id: int):
    """Return a single task by ID, or None if not found."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
    row = cur.fetchone()
    result = row_to_dict(row, cur) if row else None

    cur.close()
    conn.close()
    return result


# --- CREATE ---

def create_task(title: str, description: str, category: str, priority: str, due_date: str = None) -> dict:
    """Insert a new task and return the created row."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO tasks (title, description, category, priority, due_date)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING *
        """,
        (title, description, category, priority, due_date)
    )

    row = cur.fetchone()
    result = row_to_dict(row, cur)

    conn.commit()
    cur.close()
    conn.close()
    return result


# --- UPDATE ---

def update_task(task_id: int, fields: dict):
    """Update one or more fields on a task. Returns updated task or None if not found."""
    if not fields:
        return get_task_by_id(task_id)

    conn = get_connection()
    cur = conn.cursor()

    # Build SET clause dynamically from provided fields
    set_clause = ", ".join(f"{key} = %s" for key in fields)
    values = list(fields.values()) + [task_id]

    cur.execute(
        f"UPDATE tasks SET {set_clause} WHERE id = %s RETURNING *",
        values
    )

    row = cur.fetchone()
    result = row_to_dict(row, cur) if row else None

    conn.commit()
    cur.close()
    conn.close()
    return result


# --- DELETE ---

def delete_task(task_id: int) -> bool:
    """Delete a task by ID. Returns True if deleted, False if not found."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM tasks WHERE id = %s RETURNING id", (task_id,))
    deleted = cur.fetchone() is not None

    conn.commit()
    cur.close()
    conn.close()
    return deleted
