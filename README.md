# Smart Weather System

A comprehensive weather monitoring and prediction system with IoT integration.

## Features

- Real-time weather forecasting
- IoT sensor data monitoring
- Disaster risk assessment
- Energy resource forecasting
- Interactive global weather map
- Weather chatbot
- PDF/HTML report generation

## Deployment on Render

1. Push your code to GitHub
2. Connect your GitHub repository to Render
3. Render will automatically detect the `render.yaml` file
4. The app will be deployed with the specified configuration

## Environment Variables

Set these in your Render dashboard:
- `OPENWEATHER_API_KEY`: Your OpenWeatherMap API key (optional)

## Local Development

```bash
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000` to access the application.

## Login Credentials

- Username: admin
- Password: 123