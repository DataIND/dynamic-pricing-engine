# Dynamic Pricing Engine (Event Driven)

Production-grade backend system built with:

* Django
* Django REST Framework
* PostgreSQL
* Redis
* RabbitMQ
* Celery
* JWT Authentication

## Features

Dynamic pricing based on:

* demand velocity
* inventory levels
* competitor prices
* margin protection

## Architecture

Client → Django API → PostgreSQL
↓
Redis Cache
↓
RabbitMQ
↓
Celery Workers

## Authentication

JWT authentication using:

djangorestframework-simplejwt

Endpoints

POST /api/token/

POST /api/token/refresh/

## Run Project

Install dependencies

pip install -r requirements/base.txt

Run Docker services

docker-compose up

Run migrations

python manage.py migrate

Create admin

python manage.py createsuperuser

Run server

python manage.py runserver

Run celery

celery -A config worker -l info

RabbitMQ UI

http://localhost:15672

## API Examples

GET /api/products/

POST /api/products/

## Tech Highlights

* Event driven pricing engine
* distributed async tasks
* repository + service architecture
* JWT authentication
* Redis caching
* production folder structure
