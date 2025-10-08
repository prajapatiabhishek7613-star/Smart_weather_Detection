#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.disaster_model import assess_disaster_risk
from models.energy_model import forecast_energy_resources
from models.forecast_model import predict_weather

def test_functions():
    print("Testing disaster model...")
    try:
        result = assess_disaster_risk("Mumbai")
        print(f"Disaster risk result: {result}")
    except Exception as e:
        print(f"Disaster model error: {e}")
    
    print("\nTesting energy model...")
    try:
        result = forecast_energy_resources("Mumbai")
        print(f"Energy forecast result: {result}")
    except Exception as e:
        print(f"Energy model error: {e}")
    
    print("\nTesting weather model...")
    try:
        result = predict_weather("Mumbai")
        print(f"Weather result: {result}")
    except Exception as e:
        print(f"Weather model error: {e}")

if __name__ == "__main__":
    test_functions()