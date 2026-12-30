# Weather Tool

A small command-line tool that shows the current temperature and wind speed for any city.

It uses the free Open-Meteo API in two steps: first it finds the city's latitude and longitude, then it uses them to get the weather.

## Example

```
City: Boston
Boston: 4.1°C, wind 16.3 km/h
```

If the city can't be found, it tells you instead of crashing.

## Setup

You need Python 3 and [uv](https://docs.astral.sh/uv/).

```
uv venv
source .venv/bin/activate
uv pip install requests pytest
```

## Run

```
python3 weather.py
```

## Test

```
python3 -m pytest
```

The tests use fake responses, so they don't need the internet.

## What I learned

- Chaining two API calls, where the second one needs the result of the first
- An API can answer with status 200 and still have no results, so checking the status code isn't enough
- Testing code that calls an API without using the real website
- Adding a 2-second timeout, so the tool doesn't hang when a website is slow
- Trying up to 3 times with exponential backoff (waiting longer after each try) when a request times out or gets a 429 "too many requests" answer

Weather data by [Open-Meteo](https://open-meteo.com/)