import requests
import time

CITY_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def fetch(url, params):
    for attempt in range(3):
        try:
            response = requests.get(url, params=params, timeout=2)
        except requests.exceptions.Timeout:
            print("Too slow")
            time.sleep(2**attempt)
            continue

        if response.status_code == 429:
            print("Too many requests")
            time.sleep(2**attempt)
            continue

        if response.status_code != 200:
            return None

        return response.json()
    return None


def find_city(name):
    params = {"name": name, "count": "1"}
    data = fetch(CITY_URL, params)

    if data is None:
        return None

    results = data.get("results")

    if not results:
        return None

    city = results[0]
    return city["latitude"], city["longitude"]


def get_weather(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    }

    data = fetch(WEATHER_URL, params=params)

    if data is None:
        return None

    current_result = data.get("current")

    if current_result is None:
        return None

    return current_result["temperature_2m"], current_result["wind_speed_10m"]


def main():
    name = input("City: ").strip()
    location = find_city(name)
    if location is None:
        print(f"Could not find {name}")
        return

    latitude, longitude = location
    weather = get_weather(latitude, longitude)
    if weather is None:
        print(f"No weather available for {name}")
        return
    temp, wind = weather
    print(f"{name}: {temp}°C, wind {wind} km/h")


if __name__ == "__main__":
    main()
