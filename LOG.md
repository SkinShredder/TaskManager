# LOG.md — Project 2.1: Task Manager API

> Detailed development log for the Task Manager API project.

---

## Project Info

| Field | Value |
|---|---|
| **Project** | 2.1 Task Manager API |
| **Status** | ✅ Complete |
| **Started** | 2026-03-04 |
| **Completed** | 2026-03-04 |
| **Tech Stack** | Python, Flask, PostgreSQL, HTML/CSS/JS |
| **Repo** | github.com/SkinShredder/Task_Manager_API |

---

## Phase Log

### Phase 0 — Idea
- Defined scope: REST API + frontend for managing tasks
- Decided on Flask (lightweight, Python-based) over Django
- PostgreSQL chosen for data persistence

### Phase 1 — Plan
- Designed REST API endpoints (6 total)
- Defined database schema: tasks table with title, description, category, priority, completed, due_date, created_at
- Planned layered architecture: routes → models → db

### Phase 2 — Scaffold
- Created project folder structure
- Set up Flask app factory with Blueprint
- Configured .env + python-dotenv for credentials
- Created requirements.txt

### Phase 3 — Build (Backend)
- db.py: PostgreSQL connection via psycopg2
- models.py: CRUD functions (get_all, get_one, create, update, delete, get_overdue)
- routes.py: All 6 REST endpoints with proper HTTP methods and status codes
- Tested all endpoints in Postman

### Phase 3 — Build (Due Dates)
- Added due_date column via ALTER TABLE migration (TIMESTAMPTZ)
- Updated create_task() and update_task() to accept due_date
- Added GET /api/tasks/overdue endpoint

### Phase 3 — Build (Frontend)
- Built index.html served directly by Flask (no CORS issues)
- Implemented Fetch API calls to REST endpoints
- Dark theme UI with task cards, badges, filter buttons
- Datetime input split into date + time fields for browser compatibility

### Phase 4 — Features (Round 1)
- Delete confirmation dialog ("Er du sikker?")
- Task counter (Total / Done / Overdue)
- Sorting (newest, oldest, due date, priority)
- Edit modal — update all task fields inline

### Phase 4 — Features (Round 2)
- Live search with match highlighting
- Auto-generated category filter buttons from actual task data
- Responsive mobile layout (single column under 700px)
- Mobile form toggle button

### Phase 5 — Polish
- README.md written
- LOG.md written
- .gitignore verified (.env excluded)

### Phase 6 — Deploy
- Repository created: github.com/SkinShredder/Task_Manager_API
- Initial commit pushed to GitHub

---

## Key Learnings

- **Flask Blueprint pattern** — separates routes from app factory cleanly
- **Same-origin serving** — Flask serving HTML eliminates CORS entirely
- **Database migration** — ALTER TABLE adds columns without data loss
- **TIMESTAMPTZ** — timezone-aware timestamps in PostgreSQL
- **Environment variables** — .env keeps credentials out of version control
- **Fetch API** — async HTTP requests from vanilla JavaScript
- **REST semantics** — GET/POST/PUT/DELETE map to read/create/update/delete

---

## Technical Debt

- No user authentication — all tasks are shared (single user)
- No input validation beyond title required check
- No unit tests
- Not deployed to a cloud server (runs locally only)

---

*Log complete. Project marked done.*
