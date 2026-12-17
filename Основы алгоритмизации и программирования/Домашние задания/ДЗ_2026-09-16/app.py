from flask import Flask, render_template, request, session, redirect, abort
import secrets, os
app = Flask(__name__)
app.secret_key = os.getenv('APP_KEY') or secrets.token_hex(32)

from urllib.request import urlopen
from urllib.parse import urlencode
import json
from datetime import datetime

def fetch(url, **params):
    with urlopen(url+'?'+urlencode(params),timeout=7) as f:
        return json.load(f)

@app.get('/')
def index():
    return render_template('index.html')

@app.post('/weather')
def weather():
    try:
        cities = fetch('https://geocoding-api.open-meteo.com/v1/search',name=request.form['city'].strip(),count=1,language='ru')
        if not cities.get('results'):
            return render_template('index.html', error='Город не найден')
        c = cities['results'][0]
        w = fetch('https://api.open-meteo.com/v1/forecast', latitude=c['latitude'], longitude=c['longitude'],current='temperature_2m,wind_speed_10m,relative_humidity_2m')['current']
        return render_template('index.html', c=c, w=w, time=datetime.now().strftime('%d.%m.%Y %H:%M'))
    except (OSError,ValueError,KeyError):
        return render_template('index.html',error='Сервис временно недоступен'),503

if __name__ == '__main__':
    app.run()
