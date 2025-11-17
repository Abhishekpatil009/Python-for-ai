import requests

def get_weather(latitude,longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    data =response.json()
    return data["current"]["temperature_2m"]

paris = get_weather(48.85, 2.35)
delhi = get_weather(28.61, 77.20)
jammu = get_weather(32.73, 74.86)

print("Paris Temperature:", paris)
print("Delhi Temperature:", delhi)
print("Jammu Temperature:", jammu)