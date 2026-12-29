# Student Wellbeing Monitoring System

[![CI](https://github.com/adithinrajesh/student-wellbeing-system/actions/workflows/ci.yml/badge.svg)](https://github.com/adithinrajesh/student-wellbeing-system/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)

A Flask application that helps universities monitor student wellbeing alongside attendance and coursework, so staff can spot students who may need support early. It has role-based access, anonymous weekly surveys sent through expiring one-time links, and an analytics dashboard.

Built as a group project for the *Programming for AI* module (Group 4).

![Analytics dashboard](docs/analytics.png)

## Features

- **Role-based access control:** Admin, Course Leader, Wellbeing Officer and Student roles, with permission checks on every route
- **Student and course management:** create, edit and delete students and courses
- **Attendance and coursework tracking:** session attendance and on-time or late submissions
- **Anonymous wellbeing surveys:** weekly stress (1–5), sleep hours and mood, collected through unique links that expire after 7 days and can be used only once
- **Analytics dashboard:** weekly stress trend, attendance per student, submission statistics, and a list of students with repeated high-stress weeks
- **Individual reports:** attendance rate, submission rate, stress trend and full survey history for each student

![Individual student report](docs/report.png)

## Getting started

Requires Python 3.10 or later.

```bash
git clone https://github.com/adithinrajesh/student-wellbeing-system.git
cd student-wellbeing-system
```

```bash
python -m venv venv
source venv/bin/activate
```

On Windows, activate with `venv\Scripts\activate` instead.

```bash
pip install -r requirements.txt
```

Optionally, load fictional demo data (4 courses, 12 students, 8 weeks of surveys, attendance and coursework):

```bash
python -m src.seed_demo
```

Start the app:

```bash
python src/app.py
```

Then open http://127.0.0.1:5000. The SQLite database (`wellbeing.db`) is created automatically on first run.

### Demo accounts

| Role | Username | Password |
|---|---|---|
| Admin | admin | admin123 |
| Course Leader | leader | leader123 |
| Wellbeing Officer | officer | officer123 |

These accounts are created automatically for local demos. Set a `SECRET_KEY` environment variable and change these passwords before deploying anywhere.

## Running tests

```bash
pytest -v
```

The tests use temporary databases and cover the data models, analytics queries, password hashing and login.

## Project structure

```text
src/
├── app.py            Flask application factory and routes
├── auth.py           Password hashing, login and role-based decorators
├── database.py       SQLite schema and default users
├── models.py         Students, courses, attendance, submissions and surveys
├── analytics.py      Aggregations used by the dashboard and reports
├── survey_links.py   Expiring, single-use survey tokens
└── seed_demo.py      Fictional demo data generator
templates/            Jinja2 templates (dashboard, forms, survey pages, reports)
tests/                pytest suite
docs/                 Screenshots
```

## Security notes

- Passwords are stored as salted hashes (Werkzeug)
- Survey tokens are random, expire after 7 days and can be used only once
- Wellbeing officers see anonymised, aggregated data
- Database queries are parameterised

## Tech stack

Python · Flask · SQLite · Jinja2 · Chart.js · pytest

## Credits

Group project for the Programming for AI module. The original repository is [m-basar/student-wellbeing-system](https://github.com/m-basar/student-wellbeing-system).
