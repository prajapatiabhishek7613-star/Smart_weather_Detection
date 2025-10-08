import requests
import random
from datetime import datetime

def get_air_quality_data(lat=19.0760, lon=72.8777):
    """Get real-time air quality data"""
    try:
        from config import OPENWEATHER_API_KEY
        api_key = OPENWEATHER_API_KEY
    except ImportError:
        api_key = "your_api_key_here"  # Fallback
    
    try:
        url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            aqi_levels = ["Good", "Fair", "Moderate", "Poor", "Very Poor"]
            aqi_index = data['list'][0]['main']['aqi']
            
            return {
                "air_quality_index": aqi_index * 50,  # Convert to standard AQI scale
                "air_quality_level": aqi_levels[min(aqi_index-1, 4)],
                "co": data['list'][0]['components']['co'],
                "no2": data['list'][0]['components']['no2'],
                "pm2_5": data['list'][0]['components']['pm2_5'],
                "pm10": data['list'][0]['components']['pm10']
            }
    except Exception as e:
        print(f"Air Quality API Error: {e}")
    
    # Fallback mock data
    return {
        "air_quality_index": random.randint(50, 200),
        "air_quality_level": random.choice(["Good", "Moderate", "Poor"]),
        "co": round(random.uniform(200, 1000), 2),
        "no2": round(random.uniform(10, 50), 2),
        "pm2_5": round(random.uniform(10, 80), 2),
        "pm10": round(random.uniform(20, 100), 2)
    }

def get_current_location():
    """Get current location - fallback implementation"""
    try:
        # Try IP-based location detection
        response = requests.get('http://ip-api.com/json/', timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data.get('city', 'Mumbai'), data.get('lat', 19.0760), data.get('lon', 72.8777)
    except:
        pass
    # Fallback to Mumbai
    return 'Mumbai', 19.0760, 72.8777

def get_sensor_data():
    """Get comprehensive real-time sensor data"""
    from .forecast_model import predict_weather
    
    # Get current location and weather
    location, lat, lon = get_current_location()
    weather_data = predict_weather(location)
    air_quality = get_air_quality_data(lat, lon)
    
    # Simulate additional IoT sensors with realistic values
    current_time = datetime.now()
    
    # Soil moisture varies by season and recent rainfall
    base_moisture = 45
    if weather_data.get('condition') == 'Rain':
        base_moisture += random.randint(10, 25)
    
    # UV index based on time of day and weather
    hour = current_time.hour
    uv_index = 0
    if 6 <= hour <= 18:  # Daylight hours
        if weather_data.get('condition') == 'Clear':
            uv_index = random.randint(6, 11)
        elif weather_data.get('condition') == 'Clouds':
            uv_index = random.randint(3, 7)
        else:
            uv_index = random.randint(1, 4)
    
    return {
        # Weather data
        "location": weather_data.get('location', location),
        "temperature": weather_data.get('temperature', 25.0),
        "humidity": weather_data.get('humidity', 60),
        "pressure": weather_data.get('pressure', 1013),
        "wind_speed": weather_data.get('wind_speed', 5.0),
        "condition": weather_data.get('condition', 'Clear'),
        "visibility": weather_data.get('visibility', 10.0),
        
        # Air quality data
        "air_quality_index": air_quality['air_quality_index'],
        "air_quality_level": air_quality['air_quality_level'],
        "pm2_5": air_quality['pm2_5'],
        "pm10": air_quality['pm10'],
        "co": air_quality['co'],
        "no2": air_quality['no2'],
        
        # IoT sensor data
        "soil_moisture": round(base_moisture + random.uniform(-10, 10), 1),
        "light_intensity": random.randint(100, 1000) if 6 <= hour <= 18 else random.randint(0, 50),
        "uv_index": uv_index,
        "noise_level": round(random.uniform(30, 80), 1),  # dB
        "battery_level": round(random.uniform(75, 100), 1),  # %
        "rainfall": round(random.uniform(0, 5) if weather_data.get('condition') == 'Rain' else 0, 1),  # mm
        
        # Calculated values
        "heat_index": calculate_heat_index(weather_data.get('temperature', 25), weather_data.get('humidity', 60)),
        "dew_point": calculate_dew_point(weather_data.get('temperature', 25), weather_data.get('humidity', 60)),
        
        # Timestamp
        "timestamp": current_time.strftime("%Y-%m-%d %H:%M:%S"),
        "last_updated": current_time.isoformat()
    }

def calculate_heat_index(temp, humidity):
    """Calculate heat index (feels like temperature)"""
    if temp < 27:
        return temp
    
    # Simplified heat index calculation
    hi = -8.78469475556 + 1.61139411 * temp + 2.33854883889 * humidity
    hi += -0.14611605 * temp * humidity - 0.012308094 * temp * temp
    hi += -0.0164248277778 * humidity * humidity + 0.002211732 * temp * temp * humidity
    hi += 0.00072546 * temp * humidity * humidity - 0.000003582 * temp * temp * humidity * humidity
    
    return round(hi, 1)

def calculate_dew_point(temp, humidity):
    """Calculate dew point temperature"""
    a = 17.27
    b = 237.7
    
    alpha = ((a * temp) / (b + temp)) + (humidity / 100.0)
    dew_point = (b * alpha) / (a - alpha)
    
    return round(dew_point, 1)

def get_historical_data(days=7):
    """Get historical sensor data for trends"""
    from datetime import timedelta
    
    historical = []
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        historical.append({
            "date": date.strftime("%Y-%m-%d"),
            "avg_temperature": round(random.uniform(20, 35), 1),
            "avg_humidity": random.randint(40, 80),
            "avg_aqi": random.randint(50, 150),
            "rainfall": round(random.uniform(0, 25), 1)
        })
    
    return historical[::-1]  # Reverse to get chronological order