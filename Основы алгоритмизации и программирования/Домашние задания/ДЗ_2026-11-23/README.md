# Кабинет читателя

    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

http://127.0.0.1:8000/

Через /admin/ добавь пользователя reader. Выйди из админки и зайди на /login/ под ним. Кабинет на /profile/.

Тесты запускаются через `python manage.py test`.
