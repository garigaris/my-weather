import requests


class OpenWeatherError(Exception):
    """Исключение для ошибок при работе с OpenWeather API."""


class OpenWeatherClient:
    """Простой клиент для получения текущей погоды через OpenWeatherMap API."""

    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key: str, units: str = "metric", lang: str = "ru"):
        if not api_key or not api_key.strip():
            raise ValueError("API-ключ не может быть пустым")
        self.api_key = api_key
        self.units = units
        self.lang = lang

    def get_current_weather(self, city: str) -> dict:
        """Возвращает текущую погоду для указанного города."""
        if not city or not city.strip():
            raise ValueError("Название города не может быть пустым")

        params = {
            "q": city,
            "appid": self.api_key,
            "units": self.units,
            "lang": self.lang,
        }

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise OpenWeatherError(f"Ошибка запроса к OpenWeather API: {type(exc).__name__}") from None

        data = response.json()
        return {
            "city": data.get("name"),
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"],
        }
