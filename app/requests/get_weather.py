from dotenv import load_dotenv
import os
import requests
import logging
import datetime

load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
if not api_key:
    raise ValueError("No weather api token was provided")

def get_weather(city):
    if not city or city == "":
        raise ValueError("No city name was provided")
    base_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        r = requests.get(url=base_url)
        data = r.json()
        return data
    except Exception as e:
        logging.error(e)
        return None