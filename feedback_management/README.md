# Feedback Desk

A full-stack feedback management app built with Django. Anyone can submit a
ticket through the public form; signed-in staff get a dashboard, a
searchable ticket queue, and a way to triage each ticket (change its status
and leave an internal response).

## Features

- Public feedback form — name, email, category, subject, message, 1–5 rating
- Staff dashboard — totals, average rating, breakdowns by category and
  rating, and the latest tickets
- Ticket queue — search by keyword, filter by category / status / rating,
  paginated
- Ticket detail, status updates (New → In progress → Resolved), and
  internal response notes
- Delete with a confirmation step
- Django admin enabled for power-user management
- Custom, responsive UI (no front-end framework, no Bootstrap) styled as a
  ticket stub: perforated cards, stamped status badges, and a dial-style
  rating gauge

## Project layout

```
feedback_management/
├── manage.py
├── requirements.txt
├── feedback_management/      # project settings, root urls
└── feedback/                 # the app: models, views, forms, templates, static
    ├── models.py              # Feedback model
    ├── forms.py                # public + staff forms
    ├── views.py                # submit, dashboard, list, detail, edit, delete
    ├── urls.py
    ├── admin.py
    ├── templates/feedback/
    └── static/feedback/{css,js}
```

## Setup

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Apply migrations:

   ```bash
   python manage.py migrate
   ```

3. Create a staff account so you can sign in to the dashboard:

   ```bash
   python manage.py createsuperuser
   ```

4. Run the dev server:

   ```bash
   python manage.py runserver
   ```

5. Visit:
   - `http://127.0.0.1:8000/` — the public feedback form
   - `http://127.0.0.1:8000/login/` — staff sign-in
   - `http://127.0.0.1:8000/dashboard/` — staff dashboard (after signing in)
   - `http://127.0.0.1:8000/tickets/` — the full ticket queue
   - `http://127.0.0.1:8000/admin/` — Django admin

## Notes for production

This ships with development settings (`DEBUG = True`, SQLite, a placeholder
`SECRET_KEY`). Before deploying: set `DEBUG = False`, set `ALLOWED_HOSTS`,
move `SECRET_KEY` to an environment variable, point `DATABASES` at Postgres
or MySQL, and run `python manage.py collectstatic` behind a real static
file server (or a service like WhiteNoise / S3 / a CDN).
