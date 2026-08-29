# AssignX

AssignX is a Django-based portfolio and service website designed to showcase creative work, project details, contact information, and a community/community-style join form. The project includes a homepage, details page, contact page, chat section, and join-us flow, all built with Django templates and static assets.

## Live Demo

https://assignx.onrender.com

## Features

- Responsive landing page
- Dynamic project/content sections
- Contact form page
- Chat page
- Join Us page
- Django URL routing and template-based UI
- Static asset handling for CSS, JS, and images

## Tech Stack

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite (development)

## Project Structure

```text
BetaTest/
├── AOP/
│   ├── static/
│   ├── templates/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── __init__.py
├── BetaTest/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
├── manage.py
├── requirements.txt
├── Procfile
├── render.yaml
├── db.sqlite3
├── README.md
└── .gitignore
```

## Local Setup

1. Clone the repository
   ```bash
   git clone https://github.com/Shubhanshu1210/AssignX.git
   cd AssignX
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations
   ```bash
   python manage.py migrate
   ```

5. Start the development server
   ```bash
   python manage.py runserver
   ```

6. Open in browser
   ```text
   http://127.0.0.1:8000/
   ```

## Deployment

This project is configured for Render deployment with:

- `requirements.txt`
- `Procfile`
- `render.yaml`

## Author

Shubhanshu

## License

This project is for educational and portfolio use.
