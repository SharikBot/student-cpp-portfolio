import asyncio
import httpx

cities = {'Иркутск': (52.29, 104.28), 'Москва': (55.75, 37.62), 'Сочи': (43.6, 39.73)}


async def weather(client, city, coords):
    lat, lon = coords
    try:
        response = await client.get('https://api.open-meteo.com/v1/forecast',
                                    params={'latitude': lat, 'longitude': lon,
                                            'current': 'temperature_2m,wind_speed_10m'})
        response.raise_for_status()
        data = response.json()['current']
        return f"{city}: {data['temperature_2m']} °C, ветер {data['wind_speed_10m']} км/ч"
    except (httpx.HTTPError, KeyError, ValueError, TypeError):
        return f'{city}: нет данных'


async def collect(client):
    return await asyncio.gather(*(weather(client, city, xy) for city, xy in cities.items()))


async def main():
    async with httpx.AsyncClient(timeout=10) as client:
        for line in await collect(client):
            print(line)


if __name__ == '__main__':
    asyncio.run(main())
