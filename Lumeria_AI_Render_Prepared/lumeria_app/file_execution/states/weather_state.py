import reflex as rx
import logging
import requests
from file_execution.states.product_state import ProductState, Product


WEATHER_CODES: dict[int, str] = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Light rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Rain showers",
    81: "Heavy rain showers",
    82: "Violent rain showers",
    85: "Snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm w/ hail",
    99: "Severe thunderstorm",
}


class WeatherState(rx.State):
    location_query: str = ""
    is_loading: bool = False
    weather_error: str = ""
    location_name: str = ""
    location_country: str = ""
    temperature: float = 0.0
    apparent_temperature: float = 0.0
    humidity: int = 0
    wind_speed: float = 0.0
    precipitation: float = 0.0
    weather_code: int = 0
    weather_description: str = ""
    styling_advice: str = ""
    climate_recommendations: list[Product] = []
    has_weather: bool = False

    @rx.event
    def set_location_query(self, v: str):
        self.location_query = v

    def _climate_tags(
        self, temp: float, precip: float, wind: float
    ) -> tuple[list[str], str]:
        tags: list[str] = []
        if temp < 5:
            tags += ["cashmere", "wool", "winter", "knit", "tailoring"]
            headline = "Bundle in cashmere and layered wools."
        elif temp < 12:
            tags += ["wool", "knit", "tailoring", "cashmere"]
            headline = "Layer refined knits with structured tailoring."
        elif temp < 18:
            tags += ["knit", "linen", "tailoring", "leather"]
            headline = (
                "A light jacket and considered knitwear will serve you well."
            )
        elif temp < 24:
            tags += ["silk", "linen", "print", "knit"]
            headline = "Fluid silks and airy linens for a temperate day."
        else:
            tags += ["linen", "silk", "summer", "print"]
            headline = "Featherweight linens and silks for the warmth."
        if precip > 0.2:
            tags += ["leather", "tailoring"]
            headline += " A water-repellent outer layer is advised."
        if wind > 25:
            tags += ["wool", "cashmere"]
            headline += " Consider a windproof structured piece."
        return (tags, headline)

    @rx.event(background=True)
    async def fetch_weather(self):
        async with self:
            query = self.location_query.strip()
            if not query:
                query = "Milano"
            elif len(query) < 2:
                self.weather_error = (
                    "Please enter a city or place (min. 2 characters)."
                )
                return
            self.is_loading = True
            self.weather_error = ""
            self.has_weather = False
            self.climate_recommendations = []

        try:
            geo = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={"name": query, "count": 1, "language": "en"},
                timeout=10,
            )
            geo.raise_for_status()
            geo_data = geo.json()
            results = geo_data.get("results") or []
            if not results:
                async with self:
                    self.weather_error = (
                        f"We couldn't find '{query}'. Try a different city."
                    )
                    self.is_loading = False
                return
            loc = results[0]
            lat = loc["latitude"]
            lon = loc["longitude"]
            tz = loc.get("timezone", "auto")

            weather = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "current": "temperature_2m,apparent_temperature,relative_humidity_2m,weather_code,wind_speed_10m,precipitation",
                    "temperature_unit": "celsius",
                    "timezone": tz,
                },
                timeout=10,
            )
            weather.raise_for_status()
            current = weather.json().get("current", {})
        except requests.exceptions.Timeout:
            logging.exception("Unexpected error")
            async with self:
                self.weather_error = "The request timed out. Please try again."
                self.is_loading = False
            return
        except requests.exceptions.RequestException as e:
            logging.exception(f"Weather API error: {e}")
            async with self:
                self.weather_error = "Unable to reach the weather service."
                self.is_loading = False
            return
        except Exception as e:
            logging.exception(f"Unexpected weather error: {e}")
            async with self:
                self.weather_error = "Something went wrong. Please try again."
                self.is_loading = False
            return

        temp = float(current.get("temperature_2m", 0.0) or 0.0)
        app_temp = float(current.get("apparent_temperature", temp) or temp)
        hum = int(current.get("relative_humidity_2m", 0) or 0)
        wind = float(current.get("wind_speed_10m", 0.0) or 0.0)
        precip = float(current.get("precipitation", 0.0) or 0.0)
        code = int(current.get("weather_code", 0) or 0)
        tags, headline = self._climate_tags(temp, precip, wind)

        async with self:
            ps = await self.get_state(ProductState)
            scored: list[tuple[float, Product]] = []
            for p in ps.products:
                s = 0.0
                for t in tags:
                    if t in p["tags"]:
                        s += 1.5
                s += p["rating"] * 0.2
                if s > 0:
                    scored.append((s, p))
            scored.sort(key=lambda x: -x[0])
            self.climate_recommendations = [p for _, p in scored[:4]]

            self.location_name = loc.get("name", query)
            self.location_country = loc.get("country", "")
            self.temperature = temp
            self.apparent_temperature = app_temp
            self.humidity = hum
            self.wind_speed = wind
            self.precipitation = precip
            self.weather_code = code
            self.weather_description = WEATHER_CODES.get(
                code, "Current conditions"
            )
            self.styling_advice = headline
            self.has_weather = True
            self.is_loading = False

    @rx.event
    def clear_weather(self):
        self.has_weather = False
        self.weather_error = ""
        self.climate_recommendations = []
        self.location_query = ""