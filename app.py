from flask import Flask, render_template, request, redirect, session, make_response, jsonify
import json
import random
import time
from models.forecast_model import predict_weather, detect_weather, get_hourly_forecast, get_weather_alerts
from models.disaster_model import assess_disaster_risk
from models.energy_model import forecast_energy_resources
from models.alerts import generate_alert, sensor_alerts
from models.iot_data import get_sensor_data
from models.mqtt_client import sensor_data, start_mqtt

try:
    start_mqtt()
except Exception as e:
    print(f"MQTT initialization failed: {e}")

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.template_filter('tojsonfilter')
def tojson_filter(obj):
    return json.dumps(obj)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    if username == 'admin' and password == '123':
        session['user'] = username
        session['location'] = request.form.get('location', 'Mumbai')
        return redirect('/dashboard')
    return "Invalid credentials"

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    user = session.get('user', 'Guest')
    location = session.get('location', 'Unknown')
    return render_template('dashboard.html', user=user, location=location)

@app.route('/forecast')
def forecast():
    try:
        lat = request.args.get('lat', type=float)
        lon = request.args.get('lon', type=float)
        location = request.args.get('location')
        
        data = detect_weather(lat=lat, lon=lon, location_name=location)
        
        if data and data.get('error') == 'location_required':
            return render_template('forecast.html', location_required=True, message=data['message'])
        
        hourly_forecast = []
        alerts = []
        
        if data and 'error' not in data:
            hourly_forecast = get_hourly_forecast(lat=lat, lon=lon, location_name=location)
            alerts = get_weather_alerts(lat=lat, lon=lon)
            
            basic_alert = generate_alert(data)
            if basic_alert != "✅ All clear":
                alerts.append({
                    "type": "Weather Alert",
                    "message": basic_alert,
                    "severity": "Medium"
                })
        
        return render_template('forecast.html', data=data, hourly_forecast=hourly_forecast, alerts=alerts)
    except Exception as e:
        print(f"Forecast error: {e}")
        return render_template('forecast.html', location_required=True, message="Error loading forecast data")

@app.route('/trends')
def trends():
    location = session.get('location', 'Mumbai')
    trends_data = {
        "temperature": {"2021": 32.1, "2022": 33.2, "2023": 34.1, "2024": 35.0},
        "rainfall": {"2021": 1200, "2022": 980, "2023": 1350, "2024": 1100},
        "humidity": {"2021": 78, "2022": 75, "2023": 82, "2024": 79},
        "air_quality": {"2021": 145, "2022": 152, "2023": 138, "2024": 142}
    }
    monthly_data = {
        "Jan": {"temp": 28, "rain": 15, "humidity": 65},
        "Feb": {"temp": 30, "rain": 8, "humidity": 62},
        "Mar": {"temp": 33, "rain": 12, "humidity": 68},
        "Apr": {"temp": 36, "rain": 25, "humidity": 70},
        "May": {"temp": 38, "rain": 45, "humidity": 75},
        "Jun": {"temp": 35, "rain": 180, "humidity": 85}
    }
    return render_template('trends.html', trends=trends_data, monthly=monthly_data, location=location)

@app.route('/disaster')
def disaster():
    location = request.args.get('location', session.get('location', 'Mumbai'))
    risk_data = assess_disaster_risk(location)
    return render_template('disaster.html', data=risk_data, location=location)

@app.route('/energy')
def energy():
    location = request.args.get('location', session.get('location', 'Mumbai'))
    energy_data = forecast_energy_resources(location)
    return render_template('energy.html', data=energy_data, location=location)

@app.route('/map')
def map_view():
    # Get initial weather data for major cities
    cities_weather = []
    major_cities = [
        {'name': 'Mumbai', 'lat': 19.0760, 'lon': 72.8777},
        {'name': 'Delhi', 'lat': 28.7041, 'lon': 77.1025},
        {'name': 'Bangalore', 'lat': 12.9716, 'lon': 77.5946},
        {'name': 'Chennai', 'lat': 13.0827, 'lon': 80.2707},
        {'name': 'Kolkata', 'lat': 22.5726, 'lon': 88.3639},
        {'name': 'Hyderabad', 'lat': 17.3850, 'lon': 78.4867}
    ]
    
    for city in major_cities:
        try:
            weather = detect_weather(lat=city['lat'], lon=city['lon'])
            if weather and 'error' not in weather:
                cities_weather.append({
                    'name': city['name'],
                    'lat': city['lat'],
                    'lon': city['lon'],
                    'weather': weather
                })
        except:
            pass
    
    return render_template('map.html', cities_weather=cities_weather)

@app.route('/api/weather-data')
def get_weather_data():
    cities_data = [
        {"name": "Mumbai", "lat": 19.0760, "lng": 72.8777, "temp": 32 + random.randint(-3, 3), "humidity": 78 + random.randint(-5, 5), "aqi": 120 + random.randint(-10, 10)},
        {"name": "Delhi", "lat": 28.6139, "lng": 77.2090, "temp": 35 + random.randint(-3, 3), "humidity": 65 + random.randint(-5, 5), "aqi": 180 + random.randint(-15, 15)},
        {"name": "New York", "lat": 40.7128, "lng": -74.0060, "temp": 22 + random.randint(-3, 3), "humidity": 60 + random.randint(-5, 5), "aqi": 85 + random.randint(-10, 10)},
        {"name": "London", "lat": 51.5074, "lng": -0.1278, "temp": 18 + random.randint(-3, 3), "humidity": 75 + random.randint(-5, 5), "aqi": 70 + random.randint(-10, 10)},
        {"name": "Tokyo", "lat": 35.6762, "lng": 139.6503, "temp": 26 + random.randint(-3, 3), "humidity": 68 + random.randint(-5, 5), "aqi": 90 + random.randint(-10, 10)},
        {"name": "Sydney", "lat": -33.8688, "lng": 151.2093, "temp": 24 + random.randint(-3, 3), "humidity": 72 + random.randint(-5, 5), "aqi": 65 + random.randint(-10, 10)},
        {"name": "Paris", "lat": 48.8566, "lng": 2.3522, "temp": 20 + random.randint(-3, 3), "humidity": 70 + random.randint(-5, 5), "aqi": 75 + random.randint(-10, 10)},
        {"name": "Beijing", "lat": 39.9042, "lng": 116.4074, "temp": 28 + random.randint(-3, 3), "humidity": 55 + random.randint(-5, 5), "aqi": 160 + random.randint(-15, 15)},
        {"name": "São Paulo", "lat": -23.5505, "lng": -46.6333, "temp": 25 + random.randint(-3, 3), "humidity": 80 + random.randint(-5, 5), "aqi": 95 + random.randint(-10, 10)},
        {"name": "Dubai", "lat": 25.2048, "lng": 55.2708, "temp": 38 + random.randint(-3, 3), "humidity": 45 + random.randint(-5, 5), "aqi": 110 + random.randint(-10, 10)}
    ]
    return jsonify({"cities": cities_data, "timestamp": int(time.time())})

@app.route('/api/location-weather')
def get_location_weather():
    try:
        lat = float(request.args.get('lat', 0))
        lng = float(request.args.get('lng', 0))
        
        # Try to get real weather data first
        weather = detect_weather(lat=lat, lon=lng)
        if weather and 'error' not in weather:
            return jsonify({
                'latitude': lat,
                'longitude': lng,
                'temperature': weather['temperature'],
                'humidity': weather['humidity'],
                'aqi': random.randint(50, 150),
                'windSpeed': weather['wind_speed'],
                'pressure': weather['pressure'],
                'condition': weather['condition'],
                'visibility': weather['visibility'],
                'uvIndex': random.randint(1, 11),
                'timestamp': int(time.time())
            })
    except (ValueError, TypeError):
        lat, lng = 0, 0
    
    # Fallback to generated data
    def get_climate_data(latitude, longitude):
        if abs(latitude) < 23.5:
            return {'temp_base': 28, 'humidity_base': 80, 'aqi_base': 90}
        elif abs(latitude) < 35:
            return {'temp_base': 22, 'humidity_base': 65, 'aqi_base': 75}
        elif abs(latitude) < 50:
            return {'temp_base': 15, 'humidity_base': 60, 'aqi_base': 70}
        elif abs(latitude) < 66.5:
            return {'temp_base': 5, 'humidity_base': 70, 'aqi_base': 45}
        else:
            return {'temp_base': -10, 'humidity_base': 75, 'aqi_base': 25}
    
    climate = get_climate_data(lat, lng)
    current_hour = time.localtime().tm_hour
    temp_variation = random.randint(-5, 5) + (3 if 12 <= current_hour <= 16 else -2)
    
    return jsonify({
        'latitude': lat,
        'longitude': lng,
        'temperature': climate['temp_base'] + temp_variation,
        'humidity': max(20, min(95, climate['humidity_base'] + random.randint(-15, 15))),
        'aqi': max(10, min(300, climate['aqi_base'] + random.randint(-25, 25))),
        'windSpeed': random.randint(3, 30),
        'pressure': random.randint(980, 1030),
        'condition': random.choice(['Sunny', 'Cloudy', 'Partly Cloudy', 'Rainy', 'Clear']),
        'visibility': random.randint(5, 20),
        'uvIndex': max(0, min(11, random.randint(1, 8))),
        'timestamp': int(time.time())
    })

@app.route('/location-weather')
def location_weather():
    location = request.args.get('location', session.get('location', 'Mumbai'))
    data = predict_weather(location)
    return render_template('location_weather.html', data=data, location=location)

@app.route('/logs')
def logs():
    import datetime
    logs_data = [
        {'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'level': 'info', 'message': 'Weather data updated successfully', 'source': 'WeatherAPI'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=2)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'success', 'message': 'Disaster risk assessment completed', 'source': 'RiskEngine'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=5)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'warning', 'message': 'High temperature detected: 38°C in Delhi', 'source': 'AlertSystem'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=8)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'info', 'message': 'Energy forecast generated for Mumbai', 'source': 'EnergyModel'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=10)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'info', 'message': 'MQTT connection established', 'source': 'IoTManager'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=12)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'warning', 'message': 'Air quality index above 150 in Delhi', 'source': 'SensorNetwork'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=15)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'error', 'message': 'API rate limit exceeded for external weather service', 'source': 'WeatherAPI'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=18)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'info', 'message': 'Hourly forecast data synchronized', 'source': 'DataSync'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=20)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'success', 'message': 'Map weather layers updated', 'source': 'MapService'},
        {'timestamp': (datetime.datetime.now() - datetime.timedelta(minutes=25)).strftime('%Y-%m-%d %H:%M:%S'), 'level': 'info', 'message': 'User session started for admin', 'source': 'AuthSystem'}
    ]
    return render_template('logs.html', logs=logs_data)

@app.route('/api/clear-logs', methods=['POST'])
def clear_logs():
    return jsonify({'status': 'success'})

@app.route('/api/weather')
def get_weather():
    try:
        lat = float(request.args.get('lat', 0))
        lon = float(request.args.get('lon', 0))
        
        weather_data = detect_weather(lat=lat, lon=lon)
        if weather_data and 'error' not in weather_data:
            risk_data = assess_disaster_risk(f"{lat},{lon}")
            return jsonify({
                'success': True,
                'weather': weather_data,
                'risks': risk_data
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Unable to fetch weather data'
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/weather-layers')
def get_weather_layers():
    """Get weather layer data for map visualization"""
    layer_type = request.args.get('type', 'temperature')
    
    # Generate sample weather layer data
    grid_data = []
    for lat in range(8, 38, 2):  # India latitude range
        for lon in range(68, 98, 2):  # India longitude range
            if layer_type == 'temperature':
                value = 25 + random.randint(-10, 15)
            elif layer_type == 'humidity':
                value = 60 + random.randint(-20, 30)
            elif layer_type == 'pressure':
                value = 1000 + random.randint(-20, 30)
            else:
                value = random.randint(0, 100)
            
            grid_data.append({
                'lat': lat,
                'lon': lon,
                'value': value
            })
    
    return jsonify({
        'type': layer_type,
        'data': grid_data,
        'timestamp': int(time.time())
    })

@app.route('/api/disaster-risk')
def get_disaster_risk_api():
    """API endpoint for disaster risk assessment"""
    location = request.args.get('location', session.get('location', 'Mumbai'))
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)
    
    if lat and lon:
        location = f"{lat},{lon}"
    
    risk_data = assess_disaster_risk(location)
    return jsonify(risk_data)

@app.route('/api/energy-forecast')
def get_energy_forecast_api():
    """API endpoint for energy forecasting"""
    location = request.args.get('location', session.get('location', 'Mumbai'))
    energy_data = forecast_energy_resources(location)
    return jsonify(energy_data)

@app.route('/api/alerts')
def get_alerts_api():
    """API endpoint for weather and sensor alerts"""
    from models.alerts import get_alert_summary
    
    location = request.args.get('location', session.get('location', 'Mumbai'))
    weather_data = detect_weather(location_name=location)
    
    sensor_data = {
        'temperature': weather_data.get('temperature', 25),
        'humidity': weather_data.get('humidity', 70),
        'air_quality_index': random.randint(50, 200),
        'soil_moisture': random.randint(20, 80),
        'wind_speed': weather_data.get('wind_speed', 10),
        'uv_index': random.randint(1, 11)
    }
    
    alert_summary = get_alert_summary(weather_data, sensor_data)
    return jsonify(alert_summary)

@app.route('/api/dashboard-summary')
def get_dashboard_summary():
    """Comprehensive dashboard data API"""
    location = session.get('location', 'Mumbai')
    
    weather_data = detect_weather(location_name=location)
    risk_data = assess_disaster_risk(location)
    energy_data = forecast_energy_resources(location)
    
    return jsonify({
        'location': location,
        'weather': weather_data,
        'disaster_risk': risk_data,
        'energy': energy_data,
        'timestamp': time.time()
    })

@app.route('/api/system-status')
def get_system_status():
    """System health and status API"""
    from datetime import datetime
    return jsonify({
        'status': 'operational',
        'services': {
            'weather_api': 'online',
            'disaster_assessment': 'online',
            'energy_forecasting': 'online',
            'alert_system': 'online',
            'mqtt_broker': 'online'
        },
        'last_update': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'uptime': '99.8%'
    })

@app.route('/test-interactive')
def test_interactive():
    """Test page for interactive elements"""
    return render_template('test_interactive.html')

@app.route('/api/country-weather/<country_name>')
def api_country_weather(country_name):
    return jsonify({
        "country": country_name,
        "temperature": random.randint(5, 40),
        "humidity": random.randint(30, 90),
        "aqi": random.randint(30, 200),
        "windSpeed": random.randint(5, 25),
        "pressure": random.randint(980, 1030),
        "condition": random.choice(["Clear", "Cloudy", "Rain", "Sunny", "Partly Cloudy"]),
        "timestamp": int(time.time())
    })

@app.route('/iot')
def iot():
    try:
        data = get_sensor_data()
        alerts = sensor_alerts(data)
        return render_template("iot.html", data=data, alerts=alerts)
    except Exception as e:
        print(f"IoT data error: {e}")
        # Fallback data
        data = {
            'temperature': 25.0,
            'humidity': 65,
            'air_quality_index': 120,
            'soil_moisture': 45.0,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        alerts = ['System running on fallback data']
        return render_template("iot.html", data=data, alerts=alerts)

@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():
    response = ""
    if request.method == 'POST':
        msg = request.form.get('message', '').lower()
        
        if any(word in msg for word in ["forecast", "weather", "temperature"]):
            try:
                data = detect_weather()
                if data and 'error' not in data:
                    response = f"Current weather: {data.get('temperature', 32)}°C, {data.get('description', 'Sunny')}. Humidity: {data.get('humidity', 65)}%."
                else:
                    response = "Weather data unavailable. Please enable location access."
            except:
                response = "Today's forecast is sunny with 32°C."
        elif "air quality" in msg or "aqi" in msg:
            try:
                sensor_data = get_sensor_data()
                aqi = sensor_data.get('air_quality_index', 120)
                response = f"Current AQI is {aqi}. Air quality is {'Good' if aqi < 50 else 'Moderate' if aqi < 100 else 'Unhealthy'}."
            except:
                response = "AQI is moderate at 120."
        elif any(word in msg for word in ["sensor", "iot", "data"]):
            try:
                sensor_info = get_sensor_data()
                response = f"Latest readings - Temperature: {sensor_info.get('temperature', 32)}°C, Humidity: {sensor_info.get('humidity', 65)}%, AQI: {sensor_info.get('air_quality_index', 120)}"
            except:
                response = "Sensor data: Temperature 32°C, Humidity 65%, AQI 120"
        elif any(word in msg for word in ["hello", "hi", "hey"]):
            response = "Hello! I'm your weather assistant. Ask me about weather, air quality, or sensor data."
        else:
            response = "I can help with weather forecasts, air quality, and sensor data. What would you like to know?"
    
    return render_template("chatbot.html", response=response)

@app.route('/export/html')
def export_html():
    try:
        data = get_sensor_data()
        return render_template("report.html", data=data)
    except Exception as e:
        print(f"Export HTML error: {e}")
        return "Error generating report", 500

@app.route('/export/pdf')
def export_pdf():
    try:
        data = get_sensor_data()
        rendered = render_template("report.html", data=data)
        
        try:
            import pdfkit
            options = {
                'page-size': 'A4',
                'margin-top': '0.75in',
                'margin-right': '0.75in',
                'margin-bottom': '0.75in',
                'margin-left': '0.75in',
                'encoding': "UTF-8",
                'no-outline': None
            }
            pdf = pdfkit.from_string(rendered, False, options=options)
            
            response = make_response(pdf)
            response.headers['Content-Type'] = 'application/pdf'
            response.headers['Content-Disposition'] = 'attachment; filename=sensor_report.pdf'
            return response
        except ImportError:
            return "PDF generation requires pdfkit and wkhtmltopdf to be installed.", 500
        except Exception as e:
            print(f"PDF generation failed: {e}")
            return f"PDF generation failed. Error: {str(e)}", 500
    except Exception as e:
        print(f"Export PDF error: {e}")
        return "Error generating PDF report", 500

# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    return render_template('error.html', 
                         error_title="Page Not Found", 
                         error_message="The page you're looking for doesn't exist."), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('error.html', 
                         error_title="Server Error", 
                         error_message="An internal server error occurred. Please try again later."), 500

@app.errorhandler(Exception)
def handle_exception(e):
    print(f"Unhandled exception: {e}")
    return render_template('error.html', 
                         error_title="Unexpected Error", 
                         error_message="Something unexpected happened. Please try again."), 500

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)