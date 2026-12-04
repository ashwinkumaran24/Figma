# Event Registration Web Application

A simple event registration website built with Django and SQLite.

## Features
- Register for a workshop, hackathon, or technical symposium
- Validate required form fields
- Save registrations in an SQLite database
- Show a registration confirmation page
- View registrations through Django Admin

## Requirements
- Python 3.10+
- pip

## Setup (Windows)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Setup (macOS/Linux)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Django Admin

Create an administrator:

```bash
python manage.py createsuperuser
```

Open http://127.0.0.1:8000/admin/ and sign in.

## Project structure

```text
event-registration-django/
├── eventproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── registration/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── manage.py
└── requirements.txt
```

## Note about Figma

This repository contains the working Django application and its HTML/CSS interface. The Figma mockup and Anima export are separate design steps; no Figma account or design file is included.
