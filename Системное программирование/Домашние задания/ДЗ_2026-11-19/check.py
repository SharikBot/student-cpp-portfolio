import os
import tempfile
from pathlib import Path
from unittest.mock import AsyncMock, patch
from fastapi.testclient import TestClient

with tempfile.TemporaryDirectory() as tmp:
    os.environ['DB_NAME'] = str(Path(tmp) / 'test.db')
    os.environ['OPENWEATHER_API_KEY'] = 'offline-test'
    import main
    with TestClient(main.app) as client, patch.object(main, 'fetch_weather_from_api', new_callable=AsyncMock) as fetch:
        for city, temp, wind in [('Иркутск', -6, 7), ('Москва', 5, 3), ('Сочи', 17, 5)]:
            fetch.return_value = dict(city=city, temperature=temp, description='ясно', wind_speed=wind)
            assert client.post('/weather/' + city).is_success
        assert client.get('/history').json()['history'][0]['city'] == 'Сочи'
        stats = client.get('/analytics').json()
        assert stats['avg_temperature'] == 5.3 and stats['coldest']['city'] == 'Иркутск'
        assert len(client.get('/analytics/windy').json()) == 1
        assert client.get('/analytics/иркутск').json()['min_temperature'] == -6
        assert client.delete('/history/МОСКВА').is_success
        assert client.get('/history').json()['total'] == 2
        print('OK')
