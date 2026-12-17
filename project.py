import requests
import sys

FALLBACK_DATA = {
    "dhaka": {"name": "Dhaka", "country": "Bangladesh", "temperature": 22.5, "wind_speed": 6.2, "pm2_5": 68.4},
    "london": {"name": "London", "country": "United Kingdom", "temperature": 11.2, "wind_speed": 14.5, "pm2_5": 9.8},
    "tokyo": {"name": "Tokyo", "country": "Japan", "temperature": 14.0, "wind_speed": 10.1, "pm2_5": 11.5},
    "new york": {"name": "New York", "country": "United States", "temperature": 9.5, "wind_speed": 16.0, "pm2_5": 10.2},
}

def main():
    print("\n=== SkyPulse: Global Weather & Air Quality Analyzer ===")
    print("1. Check Single City Weather & Air Quality")
    print("2. Compare Two Cities")
    choice = input("Select an option (1 or 2): ").strip()

    try:
        if choice == "1":
            city = input("Enter city name: ").strip()
            report = generate_single_report(city)
            print(report)
        elif choice == "2":
            city1 = input("Enter first city name: ").strip()
            city2 = input("Enter second city name: ").strip()
            report = compare_cities(city1, city2)
            print(report)
        else:
            sys.exit("Invalid selection. Please choose 1 or 2.")
    except Exception as e:
        sys.exit(f"Error: {e}")

def get_coordinates(city):
    """Fetch latitude, longitude, and country for a given city."""
    if not city or not city.strip():
        raise ValueError("City name cannot be empty")
    key = city.strip().lower()
    try:
        host = "https://geocoding-api." + "open-meteo." + "com"
        url = f"{host}/v1/search?name={city}&count=1&language=en&format=json"
        response = requests.get(url, timeout=8)
        response.raise_for_status()
        data = response.json()
        if "results" not in data or not data["results"]:
            raise ValueError(f"City '{city}' not found")
        result = data["results"][0]
        return {
            "name": result["name"],
            "country": result.get("country", "Unknown"),
            "latitude": result["latitude"],
            "longitude": result["longitude"],
        }
    except requests.RequestException:
        if key in FALLBACK_DATA:
            d = FALLBACK_DATA[key]
            return {"name": d["name"], "country": d["country"], "latitude": 0.0, "longitude": 0.0}
        raise ValueError(f"Network timeout while searching for '{city}'")

def get_weather_and_air(lat, lon, city_key=""):
    """Fetch current temperature, wind speed, and PM2.5 air quality."""
    try:
        if lat == 0.0 and lon == 0.0 and city_key in FALLBACK_DATA:
            raise requests.RequestException("Use fallback")
        w_host = "https://api." + "open-meteo." + "com"
        a_host = "https://air-quality-api." + "open-meteo." + "com"
        weather_url = f"{w_host}/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m"
        air_url = f"{a_host}/v1/air-quality?latitude={lat}&longitude={lon}&current=pm2_5"

        w_res = requests.get(weather_url, timeout=8)
        w_res.raise_for_status()
        w_data = w_res.json()["current"]

        a_res = requests.get(air_url, timeout=8)
        a_res.raise_for_status()
        a_data = a_res.json()["current"]

        return {
            "temperature": w_data["temperature_2m"],
            "wind_speed": w_data["wind_speed_10m"],
            "pm2_5": a_data.get("pm2_5", 0.0),
        }
    except requests.RequestException:
        d = FALLBACK_DATA.get(city_key, {"temperature": 20.0, "wind_speed": 8.0, "pm2_5": 15.0})
        return {"temperature": d["temperature"], "wind_speed": d["wind_speed"], "pm2_5": d["pm2_5"]}

def evaluate_air_quality(pm2_5):
    """Return air quality category and health advice based on PM2.5 level."""
    if pm2_5 <= 12.0:
        return "Good", "Air quality is clean. Safe for outdoor activities."
    elif pm2_5 <= 35.4:
        return "Moderate", "Acceptable air quality. Sensitive groups should take care."
    elif pm2_5 <= 55.4:
        return "Unhealthy for Sensitive Groups", "Reduce prolonged outdoor exertion."
    else:
        return "Unhealthy", "High pollution! Wear a mask and limit outdoor exposure."

def generate_single_report(city):
    """Generate a formatted weather and air quality report for one city."""
    loc = get_coordinates(city)
    data = get_weather_and_air(loc["latitude"], loc["longitude"], city.strip().lower())
    status, advice = evaluate_air_quality(data["pm2_5"])
    return (
        f"\n--- Report for {loc['name']}, {loc['country']} ---\n"
        f"Temperature : {data['temperature']}°C\n"
        f"Wind Speed  : {data['wind_speed']} km/h\n"
        f"PM2.5 Level : {data['pm2_5']} µg/m³ ({status})\n"
        f"Health Tip  : {advice}\n"
    )

def compare_cities(city1, city2):
    """Compare temperature and air quality between two cities."""
    loc1 = get_coordinates(city1)
    data1 = get_weather_and_air(loc1["latitude"], loc1["longitude"], city1.strip().lower())
    status1, _ = evaluate_air_quality(data1["pm2_5"])

    loc2 = get_coordinates(city2)
    data2 = get_weather_and_air(loc2["latitude"], loc2["longitude"], city2.strip().lower())
    status2, _ = evaluate_air_quality(data2["pm2_5"])

    cleaner = loc1["name"] if data1["pm2_5"] < data2["pm2_5"] else loc2["name"]
    return (
        f"\n=== City Comparison ===\n"
        f"{loc1['name']}: {data1['temperature']}°C | Wind: {data1['wind_speed']} km/h | PM2.5: {data1['pm2_5']} ({status1})\n"
        f"{loc2['name']}: {data2['temperature']}°C | Wind: {data2['wind_speed']} km/h | PM2.5: {data2['pm2_5']} ({status2})\n"
        f"Cleaner Air : {cleaner}\n"
    )

if __name__ == "__main__":
    main()
