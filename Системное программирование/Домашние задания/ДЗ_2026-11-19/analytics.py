from collections import Counter
from statistics import mean


def calculate_general_stats(records):
    if not records:
        return {'message': 'Нет данных', 'total_records': 0}
    temps = [r['temperature'] for r in records]
    cities = Counter(r['city'] for r in records)
    return dict(total_records=len(records), avg_temperature=round(mean(temps), 1),
                hottest=max(records, key=lambda r: r['temperature']),
                coldest=min(records, key=lambda r: r['temperature']),
                windiest=max(records, key=lambda r: r['wind_speed']),
                most_checked_city=cities.most_common(1)[0][0])


def get_city_summary(records, city):
    temps = [r['temperature'] for r in records if r['city'].casefold() == city.casefold()]
    if not temps:
        return {'message': f'Нет данных по городу {city}'}
    avg = mean(temps)
    if avg < 0:
        advice = 'Одевайтесь тепло, на улице мороз!'
    elif avg <= 15:
        advice = 'Прохладно, лучше взять куртку.'
    else:
        advice = 'Тепло, можно идти налегке.'
    return dict(city=city, total_records=len(temps), avg_temperature=round(avg, 1),
                min_temperature=min(temps), max_temperature=max(temps), advice=advice)


def windy(records, min_speed):
    return [r for r in records if r['wind_speed'] > min_speed]
