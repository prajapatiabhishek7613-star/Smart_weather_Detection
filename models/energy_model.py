import random
from datetime import datetime

def forecast_energy_resources(location):
    """Enhanced renewable energy forecasting with location intelligence"""
    try:
        # Location-specific energy profiles
        energy_profiles = {
            'Mumbai': {'solar': 85, 'wind': 70, 'hydro': 40, 'tidal': 80},
            'Delhi': {'solar': 90, 'wind': 45, 'hydro': 30, 'tidal': 0},
            'Chennai': {'solar': 88, 'wind': 75, 'hydro': 35, 'tidal': 85},
            'Kolkata': {'solar': 80, 'wind': 65, 'hydro': 60, 'tidal': 70},
            'Bangalore': {'solar': 85, 'wind': 55, 'hydro': 45, 'tidal': 0},
            'Hyderabad': {'solar': 92, 'wind': 50, 'hydro': 40, 'tidal': 0}
        }
        
        profile = energy_profiles.get(location, {'solar': 80, 'wind': 60, 'hydro': 50, 'tidal': 30})
        
        # Seasonal and time-based adjustments
        current_month = datetime.now().month
        current_hour = datetime.now().hour
        
        # Solar adjustments
        solar_seasonal = 1.2 if 3 <= current_month <= 6 else 0.9 if 7 <= current_month <= 9 else 1.0
        solar_hourly = 1.0 if 10 <= current_hour <= 16 else 0.3
        solar_potential = min(100, profile['solar'] * solar_seasonal * solar_hourly + random.uniform(-5, 5))
        
        # Wind adjustments
        wind_seasonal = 1.3 if current_month in [6, 7, 8, 9] else 1.0
        wind_potential = min(100, profile['wind'] * wind_seasonal + random.uniform(-10, 10))
        
        # Hydro adjustments
        hydro_seasonal = 1.4 if 6 <= current_month <= 9 else 0.8
        hydro_potential = min(100, profile['hydro'] * hydro_seasonal + random.uniform(-8, 8))
        
        # Tidal (for coastal areas)
        tidal_potential = profile['tidal'] + random.uniform(-5, 5) if profile['tidal'] > 0 else 0
        
        # Determine best source
        sources = {
            'Solar': solar_potential,
            'Wind': wind_potential,
            'Hydro': hydro_potential,
            'Tidal': tidal_potential
        }
        
        best_source = max(sources, key=sources.get)
        if max(sources.values()) < 60:
            best_source = "Mixed"
        
        # Energy efficiency recommendations
        recommendations = []
        if solar_potential > 80:
            recommendations.append("Excellent solar conditions - consider solar panel installation")
        if wind_potential > 75:
            recommendations.append("Strong wind potential - wind turbines recommended")
        if hydro_potential > 70:
            recommendations.append("Good hydro conditions - micro-hydro systems viable")
        
        # Calculate carbon offset potential
        total_renewable = (solar_potential + wind_potential + hydro_potential + tidal_potential) / 4
        carbon_offset = round(total_renewable * 0.8, 1)  # Simplified calculation
        
        return {
            "location": location,
            "solar_potential": round(solar_potential, 1),
            "wind_potential": round(wind_potential, 1),
            "hydro_potential": round(hydro_potential, 1),
            "tidal_potential": round(tidal_potential, 1) if tidal_potential > 0 else None,
            "recommended_source": best_source,
            "overall_score": round(total_renewable, 1),
            "carbon_offset_potential": carbon_offset,
            "recommendations": recommendations,
            "seasonal_factor": f"{'Monsoon' if 6 <= current_month <= 9 else 'Summer' if 3 <= current_month <= 6 else 'Winter'} season",
            "last_updated": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "energy_mix": {
                "solar_percentage": round((solar_potential / total_renewable) * 100, 1) if total_renewable > 0 else 0,
                "wind_percentage": round((wind_potential / total_renewable) * 100, 1) if total_renewable > 0 else 0,
                "hydro_percentage": round((hydro_potential / total_renewable) * 100, 1) if total_renewable > 0 else 0,
                "tidal_percentage": round((tidal_potential / total_renewable) * 100, 1) if total_renewable > 0 and tidal_potential > 0 else 0
            }
        }
        
    except Exception as e:
        print(f"Error forecasting energy resources: {e}")
        return {
            "location": location,
            "solar_potential": 75.0,
            "wind_potential": 60.0,
            "hydro_potential": 50.0,
            "tidal_potential": None,
            "recommended_source": "Solar",
            "overall_score": 62.0,
            "carbon_offset_potential": 50.0,
            "recommendations": ["Energy assessment unavailable - using default values"],
            "seasonal_factor": "Unknown",
            "last_updated": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "energy_mix": {"solar_percentage": 40, "wind_percentage": 32, "hydro_percentage": 28, "tidal_percentage": 0}
        }