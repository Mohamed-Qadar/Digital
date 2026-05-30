# HelFursad — Corporate Portfolio Website

**Find opportunity. Build digital Somalia.**

A modern corporate portfolio website for HelFursad, a software development company. Built with Django, Bootstrap 5, and custom CSS.

## Features

- **Home** — Hero section, stats, services preview, featured projects, about teaser
- **About** — Company story, mission, vision, and values
- **Services** — Full service catalog with icons and descriptions
- **Projects** — Portfolio grid with detail pages and tech stack tags
- **Contact** — Contact form with company info sidebar
- **Admin Panel** — Manage all content via Django Admin

## Tech Stack

- Django 5.x
- Bootstrap 5.3
- Bootstrap Icons
- Pillow (project images)
- SQLite (development)

## Quick Start

### 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run migrations

```bash
python manage.py migrate
```

### 4. Seed demo data

```bash
python manage.py seed_demo
```

### 5. Create admin user

```bash
python manage.py createsuperuser
```

### 6. Start development server

```bash
python manage.py runserver
```

Visit:
- **Website:** http://127.0.0.1:8000/
- **Admin:** http://127.0.0.1:8000/admin/

## Admin Usage

Log in to the admin panel to manage:

| Model | Description |
|-------|-------------|
| **Site Settings** | Tagline, about text, contact info, social links, stats |
| **Services** | Add/edit services with Bootstrap icon classes |
| **Projects** | Upload images, set featured flag, tech stack, URLs |
| **Contact Messages** | View messages submitted via the contact form |

### Bootstrap Icons

For services, use Bootstrap Icons class names (e.g. `bi-code-slash`, `bi-phone`, `bi-cloud`). Browse icons at [icons.getbootstrap.com](https://icons.getbootstrap.com/).

## Project Structure

```
HelFursad/
├── helfursad/          # Django project settings
├── core/               # Main application
├── templates/          # HTML templates
├── static/             # CSS, JS, images
├── media/              # Uploaded project images
├── manage.py
└── requirements.txt
```

## Customization

- **Colors & styling:** Edit `static/css/style.css` (CSS variables at the top)
- **Content:** Use Django Admin or edit seed data in `core/management/commands/seed_demo.py`
- **Pages:** Templates are in `templates/core/`

## License

Private — HelFursad © 2026
