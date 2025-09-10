import os
from flask import Flask, render_template, request
import requests
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

# Replace with your actual OpenWeatherMap API key
# It's better to load this from environment variables in a real application
API_KEY = os.environ.get('OPENWEATHER_API_KEY') # Make sure to replace this

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    error_message = None

    if request.method == 'POST':
        city = request.form.get('city')
        if city:
            # OpenWeatherMap API endpoint
            base_url = "http://api.openweathermap.org/data/2.5/weather?"
            complete_url = f"{base_url}q={city}&appid={API_KEY}&units=metric" # units=metric for Celsius

            try:
                response = requests.get(complete_url)
                response.raise_for_status() # Raise an exception for HTTP errors (4xx or 5xx)
                data = response.json()

                if data.get("cod") == 200: # Check if the request was successful
                    main_data = data['main']
                    weather_info = data['weather'][0]

                    weather_data = {
                        "city": city.title(),
                        "temperature": main_data['temp'],
                        "feels_like": main_data['feels_like'],
                        "humidity": main_data['humidity'],
                        "description": weather_info['description'].title(),
                        "icon": weather_info['icon']
                    }
                else:
                    error_message = f"City not found or API error: {data.get('message', 'Unknown error')}"
            except requests.exceptions.RequestException as e:
                error_message = f"Could not connect to OpenWeatherMap API: {e}"
            except Exception as e:
                error_message = f"An unexpected error occurred: {e}"
        else:
            error_message = "Please enter a city name."

    return render_template('index.html', weather=weather_data, error=error_message)

if __name__ == '__main__':
    # For local development, set your API key as an environment variable
    # For example: export OPENWEATHER_API_KEY='your_api_key_here'
    # Or, for simplicity during this demo, you can directly paste it above.
    # But for a real app, environment variables are recommended.
    if API_KEY == 'YOUR_OPENWEATHER_API_KEY_HERE':
        print("WARNING: Please replace 'YOUR_OPENWEATHER_API_KEY_HERE' in app.py with your actual OpenWeatherMap API key.")
        print("Alternatively, set it as an environment variable: export OPENWEATHER_API_KEY='your_api_key'")

    app.run(debug=True) # debug=True allows for automatic reloading on code changes