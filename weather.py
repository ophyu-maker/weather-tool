import requests

CITY_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def find_city(name):
    response = requests.get(CITY_URL, params={"name": name, "count": "1"})
    if response.status_code != 200:
        return None

    data = response.json()
    results = data.get("results")
    if not results:
        return None

    city = results[0]
    return city["latitude"], city["longitude"]

def get_weather(latitude, longitude):
    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m",
        },
    )
    if response.status_code != 200:
        return None
    data = response.json()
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
