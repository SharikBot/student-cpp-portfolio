from main import asyncio, httpx, collect


async def mock(request):
    if float(request.url.params['latitude']) > 55:
        return httpx.Response(503)
    return httpx.Response(200, json={'current': {'temperature_2m': 7, 'wind_speed_10m': 12}})


async def test():
    async with httpx.AsyncClient(transport=httpx.MockTransport(mock)) as client:
        result = await collect(client)
        assert len(result) == 3 and '7 °C' in result[0] and '12 км/ч' in result[2]
        assert result[1] == 'Москва: нет данных'


asyncio.run(test())
