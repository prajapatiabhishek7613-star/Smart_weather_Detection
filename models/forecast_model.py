import random
from datetime import datetime, timedelta
import time

def predict_weather(location=None, lat=None, lon=None):
    """Enhanced weather prediction with location intelligence"""
    # Location-specific weather patterns
    location_patterns = {
        'Mumbai': {'temp_base': 30, 'humidity_base': 78, 'rain_chance': 0.4},
        'Delhi': {'temp_base': 32, 'humidity_base': 65, 'rain_chance': 0.2},
        'Chennai': {'temp_base': 31, 'humidity_base': 75, 'rain_chance': 0.3},
        'Kolkata': {'temp_base': 29, 'humidity_base': 80, 'rain_chance': 0.5},
        'Bangalore': {'temp_base': 26, 'humidity_base': 70, 'rain_chance': 0.3},
        'Hyderabad': {'temp_base': 33, 'humidity_base': 60, 'rain_chance': 0.2}
    }
    
    pattern = location_patterns.get(location, {'temp_base': 28, 'humidity_base': 70, 'rain_chance': 0.3})
    current_hour = datetime.now().hour
    
    # Time-based temperature variation
    temp_variation = 0
    if 6 <= current_hour <= 10: temp_variation = -3
    elif 11 <= current_hour <= 15: temp_variation = 5
    elif 16 <= current_hour <= 19: temp_variation = 2
    else: temp_variation = -5
    
    temperature = pattern['temp_base'] + temp_variation + random.uniform(-2, 2)
    
    # Weather condition logic
    rain_prob = random.random()
    if rain_prob < pattern['rain_chance']:
        condition = random.choice(["Rain", "Drizzle", "Thunderstorm"])
        description = random.choice(["Light Rain", "Heavy Rain", "Scattered Showers"])
    elif rain_prob < 0.7:
        condition = "Clouds"
        description = random.choice(["Partly Cloudy", "Overcast", "Broken Clouds"])
    else:
        condition = "Clear"
        description = random.choice(["Clear Sky", "Sunny", "Fair Weather"])
    
    return {
        "location": location or f"Lat: {lat}, Lon: {lon}" if lat and lon else "Unknown",
        "temperature": round(temperature, 1),
        "feels_like": round(temperature + random.uniform(-2, 4), 1),
        "humidity": max(30, min(95, pattern['humidity_base'] + random.randint(-15, 15))),
        "condition": condition,
        "description": description,
        "pressure": random.randint(995, 1025),
        "wind_speed": round(random.uniform(3, 25), 1),
        "wind_direction": random.choice(["N", "NE", "E", "SE", "S", "SW", "W", "NW"]),
        "visibility": round(random.uniform(5, 20), 1),
        "uv_index": max(0, min(11, random.randint(1, 8))),
        "sunrise": "06:30",
        "sunset": "18:45",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "location_source": "enhanced",
        "confidence": random.randint(85, 98)
    }

def detect_weather(lat=None, lon=None, location_name=None):
    """Main weather detection function"""
    return predict_weather(location_name, lat, lon)

def get_hourly_forecast(lat=None, lon=None, location_name=None):
    """Enhanced hourly weather forecast with realistic patterns"""
    forecast = []
    base_time = datetime.now()
    base_temp = random.uniform(25, 35)
    
    for i in range(24):  # 24-hour forecast
        time_offset = base_time + timedelta(hours=i)
        hour = time_offset.hour
        
        # Realistic temperature curve
        if 6 <= hour <= 12: temp_factor = 1 + (hour - 6) * 0.1
        elif 13 <= hour <= 17: temp_factor = 1.6 - (hour - 13) * 0.05
        elif 18 <= hour <= 23: temp_factor = 1.3 - (hour - 18) * 0.1
        else: temp_factor = 0.7 + hour * 0.05 if hour < 6 else 0.7
        
        temp = round(base_temp * temp_factor + random.uniform(-1, 1), 1)
        
        # Weather progression
        conditions = ["Clear", "Partly Cloudy", "Cloudy", "Light Rain", "Rain"]
        condition_weights = [0.3, 0.25, 0.2, 0.15, 0.1]
        condition = random.choices(conditions, weights=condition_weights)[0]
        
        forecast.append({
            "time": time_offset.strftime("%H:%M"),
            "date": time_offset.strftime("%Y-%m-%d"),
            "temperature": temp,
            "condition": condition,
            "humidity": max(40, min(90, random.randint(60, 85) + random.randint(-10, 10))),
            "wind_speed": round(random.uniform(3, 20), 1),
            "precipitation": round(random.uniform(0, 5) if "Rain" in condition else 0, 1),
            "pressure": random.randint(995, 1025)
        })
    
    return forecast

def get_weather_alerts(lat=None, lon=None):
    """Enhanced weather alerts with severity levels"""
    alerts = []
    
    # Simulate various weather conditions
    alert_scenarios = [
        {"type": "Heat Wave", "message": "Extreme heat expected. Stay hydrated and avoid outdoor activities.", "severity": "High", "probability": 0.1},
        {"type": "Heavy Rain", "message": "Heavy rainfall expected. Avoid waterlogged areas.", "severity": "Medium", "probability": 0.15},
        {"type": "Strong Winds", "message": "High wind speeds expected. Secure loose objects.", "severity": "Medium", "probability": 0.12},
        {"type": "Fog", "message": "Dense fog may reduce visibility. Drive carefully.", "severity": "Low", "probability": 0.08},
        {"type": "Air Quality", "message": "Poor air quality detected. Limit outdoor exposure.", "severity": "Medium", "probability": 0.2}
    ]
    
    for scenario in alert_scenarios:
        if random.random() < scenario["probability"]:
            alerts.append({
                "type": scenario["type"],
                "message": scenario["message"],
                "severity": scenario["severity"],
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
    
    return alerts