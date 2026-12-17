# Мини-библиотека

    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

http://127.0.0.1:8000/

Сначала добавь автора через /admin/. На /books/add/ выбери его и сохрани книгу. Список на /books/.

Тесты запускаются через `python manage.py test`.
