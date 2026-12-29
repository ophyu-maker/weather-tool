import requests

url = "https://geocoding-api.open-meteo.com/v1/search"


def find_city(name):
    response = requests.get(url , params={"name": name, "count":"1"})
    if response.status_code != 200:
        return None

    data = response.json()
    results = data.get("results")
    if results is None:
        return None
        
    city = results[0]
    return city["latitude"], city["longitude"]

print(find_city("Boston"))      # (42.35843, -71.05977)
print(find_city("asdfgh"))      # None