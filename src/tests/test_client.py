import unittest
from unittest.mock import MagicMock, patch
from open_weather_client import OpenWeatherClient, OpenWeatherError


class TestOpenWeatherClient(unittest.TestCase):
    def test_empty_api_key_raises(self):
        with self.assertRaises(ValueError):
            OpenWeatherClient("")

    @patch("open_weather_client.client.requests.get")
    def test_get_current_weather_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "name": "Moscow",
            "main": {"temp": 15.5, "feels_like": 14.0, "humidity": 60},
            "weather": [{"description": "ясно"}],
        }
        mock_get.return_value = mock_response

        client = OpenWeatherClient(api_key="fake_key")
        result = client.get_current_weather("Moscow")

        self.assertEqual(mock_get.call_args.args[0], "https://api.openweathermap.org/data/2.5/weather")
        self.assertEqual(result["city"], "Moscow")
        self.assertEqual(result["temp"], 15.5)
        self.assertEqual(result["description"], "ясно")


if __name__ == "__main__":
    unittest.main()
