import requests

def get_weather(city):
    api_key = "6aeaa59d5de114823af09f4c58f621dc"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        print("Invalid city name or API error")
        return

    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print("\nWeather Details")
    print("----------------")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Condition:", condition)

def main():
    print("🌦️ Basic Weather App")
    city = input("Enter city name: ")
    get_weather(city)

main()
