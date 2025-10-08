import random
import time
from datetime import datetime, timedelta

def assess_disaster_risk(location):
    """Enhanced disaster risk assessment with real-time factors"""
    try:
        # Location-based risk profiles
        risk_profiles = {
            'Mumbai': {'flood': 'High', 'drought': 'Low', 'cyclone': 'High', 'earthquake': 'Medium', 'heatwave': 'Medium'},
            'Delhi': {'flood': 'Medium', 'drought': 'High', 'cyclone': 'Low', 'earthquake': 'High', 'heatwave': 'High'},
            'Chennai': {'flood': 'High', 'drought': 'Medium', 'cyclone': 'High', 'earthquake': 'Low', 'heatwave': 'High'},
            'Kolkata': {'flood': 'High', 'drought': 'Low', 'cyclone': 'High', 'earthquake': 'Medium', 'heatwave': 'Medium'},
            'Bangalore': {'flood': 'Medium', 'drought': 'Medium', 'cyclone': 'Low', 'earthquake': 'Low', 'heatwave': 'Medium'},
            'Hyderabad': {'flood': 'Medium', 'drought': 'High', 'cyclone': 'Low', 'earthquake': 'Low', 'heatwave': 'High'}
        }
        
        # Get base risk profile
        base_risks = risk_profiles.get(location, {
            'flood': random.choice(['Low', 'Medium', 'High']),
            'drought': random.choice(['Low', 'Medium', 'High']),
            'cyclone': random.choice(['Low', 'Medium', 'High']),
            'earthquake': random.choice(['Low', 'Medium', 'High']),
            'heatwave': random.choice(['Low', 'Medium', 'High'])
        })
        
        # Seasonal adjustments
        current_month = datetime.now().month
        seasonal_factors = {
            'flood': 1.5 if 6 <= current_month <= 9 else 0.8,  # Monsoon season
            'drought': 1.3 if current_month in [3, 4, 5] else 0.9,  # Pre-monsoon
            'cyclone': 1.4 if current_month in [10, 11, 12, 4, 5] else 0.7,  # Cyclone seasons
            'heatwave': 1.6 if current_month in [4, 5, 6] else 0.8  # Summer
        }
        
        # Calculate risk scores
        risk_scores = {}
        for risk_type, base_level in base_risks.items():
            base_score = {'Low': 1, 'Medium': 2, 'High': 3}[base_level]
            seasonal_factor = seasonal_factors.get(risk_type, 1.0)
            adjusted_score = min(3, max(1, base_score * seasonal_factor + random.uniform(-0.3, 0.3)))
            
            if adjusted_score <= 1.4:
                risk_scores[risk_type] = 'Low'
            elif adjusted_score <= 2.4:
                risk_scores[risk_type] = 'Medium'
            else:
                risk_scores[risk_type] = 'High'
        
        # Calculate overall risk
        score_values = [{'Low': 1, 'Medium': 2, 'High': 3}[level] for level in risk_scores.values()]
        avg_score = sum(score_values) / len(score_values)
        
        if avg_score <= 1.5:
            overall_risk = 'Low'
        elif avg_score <= 2.5:
            overall_risk = 'Medium'
        else:
            overall_risk = 'High'
        
        # Generate alerts and recommendations
        alerts = []
        recommendations = []
        
        if risk_scores['flood'] == 'High':
            alerts.append('High flood risk detected - Monitor water levels')
            recommendations.append('Keep emergency supplies ready and avoid low-lying areas')
        
        if risk_scores['heatwave'] == 'High':
            alerts.append('Extreme heat conditions expected')
            recommendations.append('Stay hydrated and avoid outdoor activities during peak hours')
        
        if risk_scores['cyclone'] == 'High':
            alerts.append('Cyclone activity possible in the region')
            recommendations.append('Secure loose objects and stay updated with weather bulletins')
        
        return {
            'location': location,
            'flood_risk': risk_scores['flood'],
            'drought_risk': risk_scores['drought'],
            'cyclone_risk': risk_scores['cyclone'],
            'earthquake_risk': risk_scores['earthquake'],
            'heatwave_risk': risk_scores['heatwave'],
            'overall_risk': overall_risk,
            'risk_level': overall_risk,
            'alerts': alerts,
            'recommendations': recommendations,
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'seasonal_factor': f"{'Monsoon' if 6 <= current_month <= 9 else 'Summer' if 3 <= current_month <= 6 else 'Winter'} season adjustments applied"
        }
        
    except Exception as e:
        print(f"Error assessing disaster risk: {e}")
        return {
            'location': location,
            'flood_risk': 'Unknown',
            'drought_risk': 'Unknown',
            'cyclone_risk': 'Unknown',
            'earthquake_risk': 'Unknown',
            'heatwave_risk': 'Unknown',
            'overall_risk': 'Unknown',
            'risk_level': 'Unknown',
            'alerts': ['Unable to assess current risk levels'],
            'recommendations': ['Please try again later'],
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'seasonal_factor': 'Assessment unavailable'
        }