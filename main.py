import requests

def get_coordinates(city):
    url = f"https://nominatim.openstreetmap.org/search?city={city}&format=json"
    headers = {"User-Agent": "my-weather-app"}  # Required by Nominatim
    response = requests.get(url, headers=headers)
    data = response.json()

    if not data:
        return None, None

    lat = data[0]["lat"]
    lon = data[0]["lon"]
    return lat, lon

def get_weather(city):
    lat, lon = get_coordinates(city)
    if not lat or not lon:
        print(" City not found!")
        return

    # Current weather + tomorrow forecast
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&current_weather=true&"
        f"daily=temperature_2m_max,temperature_2m_min,weathercode&timezone=auto"
    )
    response = requests.get(url)
    data = response.json()

    # ---- Current Weather ----
    weather = data.get("current_weather", {})
    if not weather:
        print(" Unable to fetch weather.")
        return

    temp = weather.get("temperature")
    wind = weather.get("windspeed")
    is_day = weather.get("is_day")  # 1 = day, 0 = night
    code = weather.get("weathercode", 0)

    # Weather code meanings (simplified)
    weather_map = {
        0: " Clear Sky",
        1: " Mainly Clear",
        2: " Partly Cloudy",
        3: " Overcast",
        45: " Fog",
        48: " Depositing Rime Fog",
        51: " Light Drizzle",
        61: " Light Rain",
        71: "Light Snow",
        80: "Showers",
        95: " Thunderstorm",
    }
    description = weather_map.get(code, " Unknown")

    print(f"\n Weather in {city.title()}:")
    print(f" Temp: {temp}°C")
    print(f" Wind Speed: {wind} km/h")
    print(f"{' Daytime' if is_day else ' Nighttime'}")
    print(f" Condition: {description}")

    # ---- Tomorrow Forecast ----
    daily = data.get("daily", {})
    if daily:
        tomorrow = 1  # index 1 = tomorrow
        t_max = daily["temperature_2m_max"][tomorrow]
        t_min = daily["temperature_2m_min"][tomorrow]
        w_code = daily["weathercode"][tomorrow]
        forecast = weather_map.get(w_code, "Unknown")

        print("\n Tomorrow’s Forecast:")
        print(f" Max Temp: {t_max}°C")
        print(f" Min Temp: {t_min}°C")
        print(f" Condition: {forecast}")


if __name__ == "__main__":
    city_name = input("Enter city name: ")
    get_weather(city_name)
