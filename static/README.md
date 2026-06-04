# Django Web Application

Complete Django application structure with:
- **Dashboard**: Home page with statistics
- **Authentication**: Login and registration system
- **Blog**: Blog posts with individual detail pages
- **Data Management**: Dataset tracking with details
- **Admin Interface**: Django admin panel at /admin/

## Quick Start

1. **Install dependencies**:
```bash
pip install -r requirements.txt
# or
uv sync
```

2. **Create database and superuser**:
```bash
python manage.py migrate
python manage.py createsuperuser
```

3. **Run development server**:
```bash
python manage.py runserver
```

Visit: http://localhost:8000

## URLs

- `/` - Home page
- `/login/` - User login
- `/register/` - User registration
- `/blog/` - Blog posts list
- `/blog/<id>/` - Blog post detail
- `/data/` - Datasets list
- `/data/<id>/` - Dataset detail
- `/admin/` - Django admin panel

## Database Models

### BlogPost
- title (CharField)
- content (TextField)
- author (ForeignKey to User)
- created_at / updated_at (DateTimeField)

### Dataset
- name (CharField)
- description (TextField)
- file_path (CharField)
- rows / columns (IntegerField)
- uploaded_at (DateTimeField)
