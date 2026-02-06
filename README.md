# Django Task Manager

Full-stack task management application with user authentication, projects, task filtering, and responsive UI.

**Live Demo:** [https://django-task-manager-yi49.onrender.com](https://django-task-manager-yi49.onrender.com)

## Tech Stack

- **Backend:** Django 5.2 (LTS), PostgreSQL, Django REST Framework
- **Frontend:** Tailwind CSS (CDN), responsive mobile-first design
- **Deployment:** Docker, Render (PostgreSQL + Web Service)
- **Features:** User auth, CRUD operations, project management, task filtering

## Local Development

### Prerequisites
- Docker & Docker Compose
- Git

### Setup
```bash
git clone https://github.com/majitmambetzhumayev/django_task_manager.git
cd django_task_manager
cp .env.example .env
docker-compose up --build -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

Access: http://localhost:8000

### Development Commands
```bash
# View logs
docker-compose logs -f web

# Run migrations
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate

# Django shell
docker-compose exec web python manage.py shell

# Stop containers
docker-compose stop

# Rebuild after code changes
docker-compose up --build -d
```

## Project Structure

```
taskmanager/
├── apps/
│   ├── core/          # Home view
│   ├── users/         # Authentication (register, login)
│   └── tasks/         # Task & Project models, views, forms
├── config/
│   ├── settings/
│   │   ├── base.py           # Common settings
│   │   ├── development.py    # Dev (SQLite fallback)
│   │   └── production.py     # Prod (PostgreSQL, security)
│   ├── urls.py
│   └── wsgi.py
├── templates/         # HTML templates
├── requirements/      # Python dependencies
├── docker-compose.yml
├── Dockerfile
└── build.sh          # Render deployment script
```

## Testing

Run test suite:
```bash
# Local
pytest --cov

# Docker
docker-compose exec web pytest --cov
```

**Coverage:** 85%+ across models, views, and forms

Test structure:
- `apps/tasks/tests/` - Task management tests
- `apps/users/tests/` - Authentication tests

## Features

- User registration & authentication
- Create, read, update, delete tasks
- Project organization
- Task types & categories (user-specific)
- Priority levels & status tracking
- Due date management
- Filter tasks by status, priority, project
- Responsive mobile-first UI
- Docker containerization
- Production deployment on Render

## Deployment

Deployed on Render with:
- PostgreSQL database (free tier)
- Web Service with Gunicorn
- Automated migrations via `build.sh`
- Static files served with WhiteNoise

## License

MIT