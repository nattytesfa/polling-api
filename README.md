# Polling/Voting API

A Django REST Framework API for creating and voting on polls.

## Features
- User authentication with JWT
- Create, read, update, delete polls
- Vote on polls with duplicate prevention
- Real-time poll results
- Categories and search functionality
- Analytics and statistics

## Setup Instructions
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Install requirements: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Create superuser: `python manage.py createsuperuser`
6. Run server: `python manage.py runserver`

## API Endpoints
- `/api/auth/` - Authentication endpoints
- `/api/polls/` - Poll management endpoints
- `/api/categories/` - Category endpoints
- `/api/analytics/` - Analytics endpoints

## Technologies Used
- Django 4.2
- Django REST Framework
- Simple JWT for authentication
- SQLite (development)
