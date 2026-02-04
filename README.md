# Task Manager

## Setup
```bash
git clone <repo>
cd taskmanager
cp .env.example .env
docker-compose up --build -d
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```

Access: http://localhost:8000
