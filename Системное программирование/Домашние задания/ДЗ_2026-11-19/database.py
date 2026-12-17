import aiosqlite

from config import DB_NAME


async def init_db():
    """
    Создает таблицу weather_history при запуске сервера, если её ещё нет
    """

    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS weather_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                temperature REAL,
                description TEXT,
                wind_speed REAL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()



async def save_weather_to_db(city, temp, description, wind):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('INSERT INTO weather_history (city, temperature, description, wind_speed) VALUES (?, ?, ?, ?)',
                         (city, temp, description, wind))
        await db.commit()


async def get_weather_history():
    async with aiosqlite.connect(DB_NAME) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute('SELECT * FROM weather_history ORDER BY id DESC') as rows:
            return [dict(row) async for row in rows]


async def delete_city_history(city):
    async with aiosqlite.connect(DB_NAME) as db:
        # Встроенный lower в SQLite не меняет регистр кириллицы.
        await db.create_function('fold', 1, str.casefold)
        cur = await db.execute('DELETE FROM weather_history WHERE fold(city) = ?', (city.casefold(),))
        await db.commit()
        return cur.rowcount
