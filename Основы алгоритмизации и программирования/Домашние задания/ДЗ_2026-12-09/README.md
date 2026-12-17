# Учебный портал

Расписание на неделю, библиотека и каталог курсов. Локальный проект на Django и SQLite.

## Запуск из этой папки

    docker compose up --build -d
    docker compose exec web python manage.py createsuperuser

Открыть http://127.0.0.1:8017/ и войти через /login/ с созданной учётной записью.
Расписание заполняется при запуске. Чтобы добавить автора, зайди в /admin/, затем добавь книгу на /books/add/.

## Как проверить

1. Открой /courses/add/ без входа. Появится форма авторизации.
2. После входа введи название, описание и 31 место. Исправь на 30 и сохрани.
3. В /courses/ измени курс, затем удали его.

    docker compose exec web python manage.py test portal

В базе на томе db данные остаются после `docker compose down`. Ключ сессий генерируется при запуске. Для сохранения сессий задай постоянный DJANGO_SECRET через окружение.

[Образ](https://hub.docker.com/r/sanecka/top-django-schedule/tags) · метка lesson31
