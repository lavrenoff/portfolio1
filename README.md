# TaskFlow

Мини-приложение для управления задачами на Flask 3: регистрация, изоляция задач по пользователям, фильтры, Docker + PostgreSQL.

## Стек
- Flask 3, Flask-SQLAlchemy, Flask-Login, Flask-WTF
- PostgreSQL (прод), SQLite (локально)
- Gunicorn, Docker, docker-compose
- pytest

## Демо
🔗 https://taskflow-xxxx.onrender.com

## Скриншоты
![Список задач](docs/screenshots/tasks.png)
![Форма задачи](docs/screenshots/form.png)

## Запуск локально
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python wsgi.py