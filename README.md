# Task Manager API

A full-stack task management application built with Flask and PostgreSQL. Features a REST API backend and a vanilla HTML/CSS/JS frontend served directly by Flask.

## Live Demo

> Runs locally — requires Python and PostgreSQL. See setup instructions below.

## Screenshots

![Task Manager UI](docs/screenshot.png)

---

## Features

- Create, read, update, and delete tasks
- Set due dates and times per task
- Overdue detection — tasks past their deadline are highlighted
- Priority levels: High, Medium, Low
- Category tagging with auto-generated filter buttons
- Live search — filters tasks as you type, with match highlighting
- Sort tasks by date created, due date, or priority
- Task counter — shows total, completed, and overdue counts
- Edit modal — update any task field inline
- Delete confirmation dialog
- Responsive layout — works on mobile and desktop

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask, Blueprint |
| Database | PostgreSQL, psycopg2 |
| Frontend | HTML, CSS, JavaScript (Vanilla) |
| Environment | python-dotenv (.env) |

---

## Project Structure

```
2.1_Task_Manager_API/
├── app/
│   ├── __init__.py         # Flask app factory
│   ├── db.py               # Database connection
│   ├── models.py           # SQL query functions
│   ├── routes.py           # API endpoints + frontend route
│   └── templates/
│       └── index.html      # Frontend (served by Flask)
├── .env                    # Environment variables (not in Git)
├── .env.example            # Template for .env
├── .gitignore
├── requirements.txt
├── run.py                  # Entry point
└── README.md
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks` | Get all tasks (optional `?priority=high`) |
| GET | `/api/tasks/<id>` | Get a single task by ID |
| GET | `/api/tasks/overdue` | Get all incomplete overdue tasks |
| POST | `/api/tasks` | Create a new task |
| PUT | `/api/tasks/<id>` | Update a task |
| DELETE | `/api/tasks/<id>` | Delete a task |

### Example Request — Create Task

```json
POST /api/tasks
{
  "title": "Finish OOP assignment",
  "description": "Remember UML diagram",
  "category": "study",
  "priority": "high",
  "due_date": "2026-03-10T14:00:00"
}
```

### Example Response

```json
{
  "id": 1,
  "title": "Finish OOP assignment",
  "description": "Remember UML diagram",
  "category": "study",
  "priority": "high",
  "completed": false,
  "due_date": "2026-03-10T14:00:00+00:00",
  "created_at": "2026-03-04T12:00:00+00:00"
}
```

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/SkinShredder/Task_Manager_API.git
cd Task_Manager_API
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up PostgreSQL

Create a database and run:

```sql
CREATE TABLE tasks (
    id          SERIAL PRIMARY KEY,
    title       TEXT NOT NULL,
    description TEXT,
    category    TEXT,
    priority    TEXT DEFAULT 'medium',
    completed   BOOLEAN DEFAULT FALSE,
    due_date    TIMESTAMPTZ,
    created_at  TIMESTAMPTZ DEFAULT NOW()
);
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and fill in your database credentials:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=task_manager
DB_USER=your_username
DB_PASSWORD=your_password
```

### 5. Run the application

```bash
python run.py
```

Open your browser at `http://127.0.0.1:5000`

---

## Author

**Sebastian Larsen** — AI Student at SDU Odense  
[GitHub](https://github.com/SkinShredder) · [Portfolio](https://skinshredder.github.io)
