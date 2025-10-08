def generate_alert(forecast):
    """Generate weather alerts based on forecast data"""
    try:
        if forecast.get("condition") == "Stormy":
            return "⚠️ Storm Alert: Stay indoors!"
        elif forecast.get("temperature", 0) > 38:
            return "🔥 Heat Alert: Stay hydrated!"
        return "✅ All clear"
    except Exception as e:
        print(f"Error generating alert: {e}")
        return "⚠️ Alert system unavailable"

def sensor_alerts(data):
    """Generate alerts based on sensor data"""
    try:
        alerts = []
        if data.get("soil_moisture", 100) < 30:
            alerts.append("⚠️ Low soil moisture — irrigation needed.")
        if data.get("air_quality_index", 0) > 150:
            alerts.append("🚨 Poor air quality — wear a mask.")
        if data.get("wind_speed", 0) > 50:
            alerts.append("🌪️ High wind speed — secure outdoor items.")
        return alerts or ["✅ All sensors normal."]
    except Exception as e:
        print(f"Error generating sensor alerts: {e}")
        return ["⚠️ Alert system unavailable"]

def get_alert_summary(weather_data, sensor_data):
    """Get comprehensive alert summary"""
    try:
        alerts = {
            'weather_alerts': [],
            'sensor_alerts': [],
            'risk_level': 'Low',
            'total_alerts': 0
        }
        
        # Weather alerts
        if weather_data and 'error' not in weather_data:
            temp = weather_data.get('temperature', 25)
            condition = weather_data.get('condition', 'Clear')
            
            if temp > 35:
                alerts['weather_alerts'].append({
                    'type': 'Heat Warning',
                    'message': f'High temperature: {temp}°C',
                    'severity': 'High'
                })
            
            if condition in ['Rain', 'Thunderstorm', 'Stormy']:
                alerts['weather_alerts'].append({
                    'type': 'Weather Alert',
                    'message': f'{condition} conditions expected',
                    'severity': 'Medium'
                })
        
        # Sensor alerts
        if sensor_data:
            aqi = sensor_data.get('air_quality_index', 0)
            if aqi > 150:
                alerts['sensor_alerts'].append({
                    'type': 'Air Quality',
                    'message': f'Poor air quality: AQI {aqi}',
                    'severity': 'High'
                })
            
            humidity = sensor_data.get('humidity', 50)
            if humidity > 85:
                alerts['sensor_alerts'].append({
                    'type': 'Humidity',
                    'message': f'High humidity: {humidity}%',
                    'severity': 'Low'
                })
        
        # Calculate risk level
        total_alerts = len(alerts['weather_alerts']) + len(alerts['sensor_alerts'])
        alerts['total_alerts'] = total_alerts
        
        if total_alerts >= 3:
            alerts['risk_level'] = 'High'
        elif total_alerts >= 1:
            alerts['risk_level'] = 'Medium'
        
        return alerts
        
    except Exception as e:
        print(f"Error generating alert summary: {e}")
        return {
            'weather_alerts': [],
            'sensor_alerts': [],
            'risk_level': 'Unknown',
            'total_alerts': 0,
            'error': str(e)
        }