# Task Management API

## Technologies

- Python 3.12+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Uvicorn

---

## Project Setup

Clone the repository.

```bash
git clone <repository-url>
```

Go to the backend folder.

```bash
cd backend
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate it.

Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

Git Bash

```bash
source .venv/Scripts/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file using `.env.example`.

Example:

```env
APP_NAME=Task Management API
DEBUG=True

DB_HOST=localhost
DB_PORT=5432
DB_NAME=task_management
DB_USER=postgres
DB_PASSWORD=your_password
```

---

## Database Setup

Create a PostgreSQL database named:

```
task_management
```

Update the database credentials in the `.env` file.

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```