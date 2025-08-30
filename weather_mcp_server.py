from mcp.server.fastmcp import FastMCP
import requests
import os
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("WeatherApp")

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

@mcp.tool()
def get_weather(city: str) -> str:
    """Get current weather of a given city using OpenWeatherMap API"""
    if not OPENWEATHER_API_KEY:
        raise RuntimeError("Missing OPENWEATHER_API_KEY in environment")

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)
    if response.status_code != 200:
        return f"⚠️ Could not fetch weather for {city}. Error: {response.text}"

    data = response.json()
    weather = data["weather"][0]["description"].capitalize()
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]

    return f"🌍 {city}: {weather}, {temp}°C (Feels like {feels_like}°C)"

if __name__ == "__main__":
    mcp.run()
