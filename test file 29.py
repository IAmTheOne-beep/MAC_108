# - 1. API returns JSON Payload (string)
# - 2. Python parses into Native Dictionary

import requests
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
print(response)
#Printing JSON formats before conversion returns <Response [200]>, our successfull connection
#to the internet
payload = response.json() # Converst JSON text to Python dictionary

# Accessing data via key-value looksups:
print(payload)
title = payload["title"]
print("Task title:", title)

#1. Python sends a  GET request using requests.get
#2. The servers replies with a giant text string in JSON format { "name": "value" }
#3. .json() converst text into keys and values we can inspect

data = {
    "latitude": 40.71,
    "current_weather": {"temperature": 72.5, "windspeed": 12.4}
}

#We can print out the specific value for the key "current_weather" using this:
print(data["current_weather"])

#We can isolate out values by using:
temp = data["current_weather"]["temperature"]
print(temp)


import requests

class WeatherClient:
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        print("WeatherClient Initialized Successfully!")

    def get_weather(self, lat, lon):
        url = f"{self.base_url}?latitude={lat}&longitude={lon}&current_weather=true"
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()  # Added back the parentheses!
        except requests.exceptions.RequestException as e:
            print(f"API connection failed: {e}")
            return None

# 1. Instantiate the class
weather_bot = WeatherClient()

# 2. Fetch data for New York City
data = weather_bot.get_weather(40.71, -74.00)

# 3. Print the temperature safely
if data:
    temp = data["current_weather"]["temperature"]
    print(f"Current Temp: {temp}°C")
else:
    print("Failed to retrieve weather data.")