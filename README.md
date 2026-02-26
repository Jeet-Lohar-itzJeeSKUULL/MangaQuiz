# Quiz & Assessment - Phase 1 Scaffold

Dev quickstart (Windows):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
# After adding all scaffold files, create migrations and migrate:
python manage.py makemigrations accounts
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver