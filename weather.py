import requests
from config import API_KEY


API_KEY = "c5770beb051f000e57437847e479f9b2"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        display_weather(data)
    else:
        print("City not found. Please try again.")

def display_weather(data):
    city = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]

    print("\n===== Weather Report =====")
    print(f"City        : {city}")
    print(f"Temperature : {temperature} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Condition   : {description.capitalize()}")

def main():
    print("Weather Forecast Application")
    city = input("Enter city name: ")
    get_weather(city)

if __name__ == "__main__":
    main()
