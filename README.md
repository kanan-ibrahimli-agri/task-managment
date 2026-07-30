# task-managment

Develop branch added. 

# Running the project with Docker

## Prerequisites

- Docker
- Docker Compose

## Setup

1. Clone the repository

```bash
git clone <repository-url>
cd task-managment
```

2. Create an environment file

Copy:

```text
backend/.env.example
```

to:

```text
backend/.env
```

and update the values if necessary.

3. Build and start the application

```bash
docker compose up --build
```

The application will be available at:

- http://localhost:8000/docs
- http://localhost:8000/health
- http://localhost:8000/health/db

## Stop the application

```bash
docker compose down
```

To remove the database volume as well:

```bash
docker compose down -v
```