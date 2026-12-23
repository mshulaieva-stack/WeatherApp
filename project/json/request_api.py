import os
import requests
from datetime import datetime, timezone, timedelta

from .json_write import write_json
from .json_reader import read_json
from .env_reader import get_env_key

API = get_env_key("API")
API_KEY = get_env_key("API_KEY")
WEATHER_LANG = get_env_key("WEATHER_LANG")
API_FORECAST = get_env_key("API_FORECAST")

#функція у якій за допомогою datetime отримуємо поточний час у місті з тим часовим поясом який ми отримали з API
def get_city_time (timezone_offset):
    city_time = timezone(timedelta(seconds= timezone_offset))
    return datetime.now(city_time).strftime("%H:%M")

#функція у якій ми робимо запит до API і отримуємо дані про погоду, записуємо все у файли в папці data
def get_weather_data(city):
    
    #форматування назв файлів маленькими буквами, з розширеннням json
    file_name = f"{city.lower()}.json"
    request_api = requests.get(f"{API}?q={city}&appid={API_KEY}&lang={WEATHER_LANG}&units=metric")
    write_json(file_name, request_api.json(), "data")
    json_path = os.path.abspath(os.path.join(__file__,"..", "..", "..", "data", file_name))
    
    #читаємо отримані дані з файлу і перетворюємо їх у словник
    data = read_json(json_path)
    
    #повертаємо словник з даними які отримали з API
    return {
        "city": data["name"],
        "time": get_city_time(data["timezone"]),
        "description": data["weather"][0]["description"].capitalize(),
        "temp": round(data["main"]["temp"]),
        "t_max": round(data["main"]["temp_max"]),
        "t_min": round(data["main"]["temp_min"]),
        "icon": data["weather"][0]["icon"],
        "timezone": data["timezone"]
    }

#функція для отримання прогнозу погоди кожні 3 години
def get_forecast_data(city):
    
    file_name = f"{city.lower()}_forecast.json"
    response = requests.get(f"{API_FORECAST}?q={city}&appid={API_KEY}&lang={WEATHER_LANG}&units=metric")
    
    write_json(file_name, response.json(), "forecast_data")
    json_path = os.path.abspath(os.path.join(__file__,"..", "..", "..", "forecast_data", file_name))
    
    data_forecast = read_json(json_path)
    
    #повертаємо список з 8 словарів по ключу "list"
    return data_forecast["list"][:8]