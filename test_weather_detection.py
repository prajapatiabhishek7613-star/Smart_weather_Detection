#!/usr/bin/env python3
"""
Test script for the new weather detection system
"""

from models.forecast_model import detect_weather, get_weather_by_coordinates, get_ip_location

def test_weather_detection():
    print("🌤️ Testing Weather Detection System")
    print("=" * 50)
    
    # Test 1: Location required (no parameters)
    print("\n1. Testing without location (should prompt for location):")
    result = detect_weather()
    print(f"Result: {result}")
    
    # Test 2: Test with coordinates (Mumbai)
    print("\n2. Testing with Mumbai coordinates:")
    result = detect_weather(lat=19.0760, lon=72.8777)
    if result and 'error' not in result:
        print(f"Location: {result['location']}")
        print(f"Temperature: {result['temperature']}°C")
        print(f"Condition: {result['description']}")
        print(f"Source: {result['location_source']}")
    else:
        print(f"Error or fallback: {result}")
    
    # Test 3: Test with city name
    print("\n3. Testing with city name (New York):")
    result = detect_weather(location_name="New York")
    if result and 'error' not in result:
        print(f"Location: {result['location']}")
        print(f"Temperature: {result['temperature']}°C")
        print(f"Condition: {result['description']}")
        print(f"Source: {result['location_source']}")
    else:
        print(f"Error or fallback: {result}")
    
    # Test 4: Test IP location fallback
    print("\n4. Testing IP location detection:")
    ip_location = get_ip_location()
    if ip_location:
        print(f"IP Location: {ip_location['city']}, {ip_location['country']}")
        print(f"Coordinates: {ip_location['lat']}, {ip_location['lon']}")
    else:
        print("IP location detection failed")
    
    print("\n✅ Weather detection system test completed!")

if __name__ == "__main__":
    test_weather_detection()