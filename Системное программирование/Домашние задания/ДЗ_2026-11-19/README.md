# История погоды

Основа — [шаблон с занятия](https://github.com/JovannaSG/Simple_backedn_forecast_analitics).
Добавил сохранение в SQLite, поиск по городу, статистику и фильтр по ветру.

    python -m pip install -r requirements.txt
    python check.py

Для реальных запросов нужен файл .env со строкой OPENWEATHER_API_KEY=ваш_ключ.
Запуск через `python -m uvicorn main:app`. В http://127.0.0.1:8000/docs сначала вызови POST /weather/{city}, затем GET /history и GET /analytics.

requests.get ждёт ответ и блокирует поток. asyncio.to_thread переносит это ожидание в другой поток, пока сервер принимает остальные запросы.
