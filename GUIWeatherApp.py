import tkinter as tk
import requests
import time

def get_city():
    city = entry.get()
    result_label.config(text="Loading weather...")
    window.update()
    long_lat_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json"
    response = requests.get(long_lat_url)
    long_lat_data = response.json()

    if 'results' not in long_lat_data:
        time.sleep(3)
        result_label.config(text="City not found")
        return

    longitude = long_lat_data['results'][0]['longitude']
    latitude = long_lat_data['results'][0]['latitude']

    api_url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m,precipitation&wind_speed_unit=mph&temperature_unit=fahrenheit'
    response_api = requests.get(api_url)
    api_data = response_api.json()

    temperature = api_data['current']['temperature_2m']
    wind_speed = api_data['current']['wind_speed_10m']
    precipitation1 = api_data['current']['precipitation']

    time.sleep(5)

    temperature_label.config(text=f"🌡Temperature: {temperature}°F")
    wind_speed_label.config(text=f"💨wind speed: {wind_speed} MPH")
    precipitation_label.config(text=f"🌧precipitation: {precipitation1}mm")



window = tk.Tk()
window.resizable(False, False)
window.title("Weather App")
window_width = 500
window_height = 700
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
window.geometry(f"{window_width}x{window_height}+{x}+{y}")
BG = "#0f172a"
CARD = "#1e293b"
TEXT = "#e2e8f0"

window.configure(bg=BG)
#UI

card = tk.Frame(window, bg=CARD, padx=20, pady=20)
card.pack(pady=30)

title = tk.Label(card, text="🌤 Weather App", font=("Arial", 18, "bold"), fg=TEXT, bg=CARD)
title.pack(pady=10)

label = tk.Label(card, text="Enter a city below", font=("Arial", 18, "bold"),fg=TEXT, bg=CARD)
label.pack(pady=20)

entry = tk.Entry(card, font=("Arial", 14), justify="center", bg=BG, fg=TEXT, insertbackground=TEXT)
entry.pack(pady=20)

button = tk.Button(card, text="Get Weather", command=get_city, font=("Arial", 12), fg=BG, bg="lightblue")
button.pack(pady=10)

result_label = tk.Label(card, text="", font=("Arial", 19, "bold"), fg=TEXT, bg=CARD)
result_label.pack(pady=20)

temperature_label = tk.Label(card, text="", font=("Arial",30 ,"bold"), fg=TEXT, bg=CARD)
temperature_label.pack(pady = 20)

wind_speed_label = tk.Label(card, text="", font=("Arial",19,"bold"), fg=TEXT, bg=CARD)
wind_speed_label.pack(pady = 20)

precipitation_label = tk.Label(card, text="", font=("Arial",19,"bold"), fg=TEXT, bg=CARD)
precipitation_label.pack(pady = 20)

window.mainloop()