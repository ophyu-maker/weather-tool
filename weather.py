import requests

CITY_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def find_city(name):
    response = requests.get(CITY_URL, params={"name": name, "count": "1"})
    if response.status_code != 200:
        return None

    data = response.json()
    results = data.get("results")
    if results is None:
        return None

    city = results[0]
    return city["latitude"], city["longitude"]


# response = requests.get(WEATHER_URL, params={
#     "latitude": 42.35843,
#     "longitude": -71.05977,
#     "current": "temperature_2m,wind_speed_10m",
# })
# data = response.json()
# result = data.get("current")
# print(result["temperature_2m"], result['wind_speed_10m'])

def get_weather(latitude, longitude):
    response = requests.get(WEATHER_URL, params={
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,wind_speed_10m",
    })
    if response.status_code != 200:
        return None
    data = response.json()
    current_result = data.get("current")
    if current_result is None:
        return None
    return current_result["temperature_2m"], current_result["wind_speed_10m"]

latitude, longitude = find_city("Boston")
print(get_weather(latitude, longitude))