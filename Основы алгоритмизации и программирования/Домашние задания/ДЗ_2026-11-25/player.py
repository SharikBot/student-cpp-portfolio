import os
from getpass import getpass

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portal.settings')
import django
django.setup()
from django.contrib.auth.models import User

if User.objects.filter(username='player1').exists():
    print('player1 уже есть')
else:
    password = getpass('Придумай пароль для player1: ')
    if password:
        User.objects.create_user('player1', first_name='Алексей', password=password)
        print('Игрок создан')
