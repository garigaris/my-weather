# OpenWeather Client

Простой Python-пакет для получения текущей погоды через OpenWeatherMap API.

## Установка

```bash
python -m pip install .
```

## Пример использования

```python
from open_weather_client import OpenWeatherClient

client = OpenWeatherClient(api_key="ВАШ_API_КЛЮЧ")
weather = client.get_current_weather("Saint Petersburg")
print(weather)
```

## Ссылка на исходный код

[Репозиторий проекта на GitHub](https://github.com/garigaris/my-weather)
