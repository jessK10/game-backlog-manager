# Game Backlog Manager

A full-stack application for managing game development tickets built with **FastAPI** (Python) and **Vue 3** (JavaScript).

## Features

- View all tickets in a clean, responsive UI
- Edit ticket status, severity, and assignee
- Create new tickets
- Persistent storage (JSON file)
- Backend validation with clear error messages
- Changes persist across browser refresh and server restart

## Project Structure

```
game-backlog-manager/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI routes
│   │   ├── models.py        # Pydantic models
│   │   ├── storage.py       # JSON persistence layer
│   │   ├── seed.txt         # Initial seed data
│   │   └── data.json        # Persisted data (auto-created)
│   ├── tests/
│   │   └── test_api.py      # pytest tests
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── main.js
│   │   ├── style.css
│   │   ├── api.js           # API layer
│   │   ├── App.vue
│   │   └── components/
│   │       ├── TicketList.vue
│   │       ├── TicketCard.vue
│   │       └── NewTicketForm.vue
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
└── README.md
```

## Data Storage

Tickets are persisted to `backend/app/data.json`. This file is:
- Auto-created on first run from `seed.txt`
- Updated atomically on every change
- Survives server restarts

## Setup & Run

### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload --port 8000
```

Backend will be available at: http://localhost:8000

API documentation (auto-generated): http://localhost:8000/docs

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at: http://localhost:5173

## Running Tests

```bash
cd backend

# Activate virtual environment if not already active
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Run tests
pytest tests/ -v
```

## API Endpoints

| Method | Endpoint | Description |

| GET | `/tickets` | Get all tickets |
| PUT | `/tickets/{id}` | Update ticket (status, severity, assignee) |
| POST | `/tickets` | Create new ticket (title, type) |

### Allowed Values

- **type**: `bug`, `feature`
- **status**: `open`, `in_progress`, `done`
- **severity**: `low`, `medium`, `high`
- **assignee**: any string (use `"none"` for unassigned)

## Validation

The backend uses Pydantic for strict validation:
- Required fields must be present
- Only allowed enum values accepted
- Unknown fields are rejected (HTTP 422)
- Clear error messages returned to frontend
