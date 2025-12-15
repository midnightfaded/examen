import requests

def get_weather(city: str, api_key: str) -> dict:
    url = "https://api.weatherapi.com/v1/current.json"
    params = {
        "key": api_key,
        "q": city,
        "aqi": "no",
        "lang": "es"
    }

    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()

    location = data.get("location", {})
    current = data.get("current", {})
    condition = current.get("condition", {}) or {}

    return {
        "ciudad": location.get("name", city),
        "pais": location.get("country", ""),
        "temperatura_c": float(current.get("temp_c")),
        "sensacion_c": float(current.get("feelslike_c")),
        "humedad_pct": int(current.get("humidity")),
        "viento_kph": float(current.get("wind_kph")),
        "condicion": condition.get("text", ""),  # 👈 ahora en español
        "raw": data,
    }
