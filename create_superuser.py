"""
Run once after migrations:
  python create_superuser.py
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config_main.settings')
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'Admin@1234')
    print("Superuser created  →  username: admin  |  password: Admin@1234")
else:
    print("Superuser already exists.")
