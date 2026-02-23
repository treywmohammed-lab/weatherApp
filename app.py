
import tkinter as tk  # GUI interface
from tkinter import ttk
import requests

api_key = "Place your API here"

root = tk.Tk()
root.title('Weather App')
root.geometry('600x600')
frm = ttk.Frame(root, padding=10)
frm.place(rely=0.25, relx=0.5, anchor="center")

ttk.Label(frm, text='What city are you from? ').grid(column=0, row=1, pady=5)
entryCity = ttk.Entry(frm)
entryCity.grid(column=1, row=1, pady=5)

ttk.Label(frm, text='What State are you in?').grid(column=0, row=2, pady=5)
entryState = ttk.Entry(frm)
entryState.grid(column=1, row=2)

city = ttk.Label(frm, text='')
city.grid(column=0, row=4, columnspan=2, pady=5)

resultLabel = ttk.Label(frm, text="")
resultLabel.grid(column=0, row=5, columnspan=2, pady=5)

forcast_display = ttk.Label(frm, text='')
forcast_display.grid(column=0, row=6)


def show():
    # openWeatherMap API instructions
    cityName = (entryCity.get())
    stateCode = (entryState.get())
    countryCode = 'US'

    limit = 1

    api_call = f'https://api.openweathermap.org/geo/1.0/direct?q={cityName},{stateCode},{countryCode}&limit={limit}&appid={api_key}'

    try:
        response = requests.get(api_call)
        response.raise_for_status()  # Catches bad HTTP responses
        data = response.json()

        if data:

            lat = data[0]['lat']
            lon = data[0]['lon']
            cityEntry = data[0]['name']
            stateEntry = data[0]['state']

            weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=imperial"
            weather_response = requests.get(weather_url)
            weather_data = weather_response.json()

            current_temperature = weather_data['main']['temp']

            feels_like = weather_data['main']['feels_like']

            city.config(text=f'{cityEntry}, {stateEntry}')
            resultLabel.config(
                text=f"Currently, it's {int(current_temperature)} degrees outside. It does feel like {int(feels_like)} degrees")

            forcast_url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={api_key}&units=imperial"
            forcast_response = requests.get(forcast_url)
            forcast_data = forcast_response.json()

            # forcast_display.config(text=f'Forcast dislay')
            # print(forcast_url)
        else:
            resultLabel.config(text="City not found.")
            city.config(text=f'{cityName}, {stateCode}')
    except requests.exceptions.RequestException as e:
        print("API Error:", e)

    # reseting form
    entryCity.delete(0, tk.END)
    entryState.delete(0, tk.END)


ttk.Button(frm, text='Submit', command=show).grid(
    column=0, row=3, pady=5)
ttk.Button(frm, text="Quit", command=root.destroy).grid(
    column=1, row=3, pady=5)


root.mainloop()
