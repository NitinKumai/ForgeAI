import json
from urllib.parse import urlencode
from urllib.request import urlopen
def get_weather(
    latitude: float,
    longitude: float
) -> dict:
    parameters = urlencode({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    })
    url = (
        "https://api.open-meteo.com/v1/forecast?"
        + parameters
    )
    with urlopen(url, timeout=10) as response:
        return json.loads(
            response.read().decode("utf-8")
        )
