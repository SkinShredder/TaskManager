"""
===============================================
FILE: routes.py
PURPOSE: All HTTP route handlers for the Task Manager API
PROJECT: Task Manager API
AUTHOR: Sebastian Larsen
DATE: 2026-03-03
===============================================
"""

from flask import Blueprint, jsonify, request, render_template
import app.models as models

# Blueprint groups all task routes under one object
tasks_bp = Blueprint("tasks", __name__)


# --- Serve frontend ---
@tasks_bp.route("/")
def index():
    return render_template("index.html")


# --- GET all tasks (with optional filters) ---
@tasks_bp.route("/api/tasks", methods=["GET"])
def get_tasks():
    category = request.args.get("category")
    priority = request.args.get("priority")
    tasks = models.get_all_tasks(category=category, priority=priority)
    return jsonify(tasks), 200


# --- GET overdue tasks (due_date in the past, not completed) ---
@tasks_bp.route("/api/tasks/overdue", methods=["GET"])
def get_overdue_tasks():
    tasks = models.get_overdue_tasks()
    return jsonify(tasks), 200


# --- GET single task by ID ---
@tasks_bp.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = models.get_task_by_id(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task), 200


# --- POST create new task ---
@tasks_bp.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    # title is required — reject if missing
    if not data or not data.get("title"):
        return jsonify({"error": "title is required"}), 400

    task = models.create_task(
        title=data.get("title"),
        description=data.get("description"),
        category=data.get("category"),
        priority=data.get("priority", "medium"),
        due_date=data.get("due_date")
    )
    return jsonify(task), 201


# --- PUT update existing task ---
@tasks_bp.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Only allow known fields to be updated
    allowed = {"title", "description", "category", "priority", "completed", "due_date"}
    fields = {k: v for k, v in data.items() if k in allowed}

    task = models.update_task(task_id, fields)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task), 200


# --- DELETE task ---
@tasks_bp.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    deleted = models.delete_task(task_id)
    if not deleted:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": f"Task {task_id} deleted"}), 200
