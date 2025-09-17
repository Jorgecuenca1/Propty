#!/usr/bin/env python
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'propty.settings')
django.setup()

from accounts.models import User

def create_superuser():
    if not User.objects.filter(is_superuser=True).exists():
        user = User.objects.create_user(
            username='admin',
            email='admin@propty.com',
            password='admin123',
            first_name='Admin',
            last_name='Propty',
            user_type='ADMIN',
            is_staff=True,
            is_superuser=True,
            is_verified=True
        )
        print(f'Superusuario creado: {user.username}')
        print('Usuario: admin')
        print('Contraseña: admin123')
    else:
        print('Ya existe un superusuario')

if __name__ == '__main__':
    create_superuser()