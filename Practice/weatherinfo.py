import requests

city = input("Enter city name: ")

url = "https://wttr.in/" + city + "?format=j1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    current = data["current_condition"][0]

    print("City:", city)
    print("Temperature:", current["temp_C"], "°C")
    print("Humidity:", current["humidity"], "%")
    print("Weather:", current["weatherDesc"][0]["value"])

except requests.RequestException:
    print("Unable to fetch weather information")

except (KeyError, IndexError, ValueError):
    print("Invalid weather data received")