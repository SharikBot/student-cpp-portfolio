# Каталог курсов

    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

http://127.0.0.1:8000/

На /courses/add/ можно добавить курс. Для проверки попробуй указать 0 или 31 место. Изменить курс можно из списка /courses/.

Тесты запускаются через `python manage.py test`.
