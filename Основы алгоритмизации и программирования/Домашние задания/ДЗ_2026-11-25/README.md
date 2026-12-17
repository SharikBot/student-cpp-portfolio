# Учебный портал


В одном проекте собрал расписание, мини-библиотеку, кабинет игрока и каталог курсов. Данные храню в SQLite.

## Локальный запуск
    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Откройте http://127.0.0.1:8000/ . В /admin/ можно создать авторов, занятия и пользователя player1 с именем Алексей. Вход доступен на /login/, кабинет читателя на /profile/, клуб на /club/. Для входа сразу в клуб используйте /login/?next=/club/. Доступ к управлению курсами требует входа.

## Проверка
    python manage.py test portal

## Docker
    docker compose up --build
    docker compose exec web python manage.py createsuperuser

Постоянный ключ задай в переменной окружения DJANGO_SECRET. Без неё при каждом локальном запуске создаётся случайный ключ.

После миграций игрока можно добавить и без админки. Запусти `python player.py`, задай пароль и войди под player1 на /login/.
