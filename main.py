import requests
import tkinter as tk
from geopy.geocoders import Nominatim
from PIL import ImageTk, Image
FONT = ("Malgun Gothic", 10, "normal")
api_key = "Weatherbit api"

window = tk.Tk()
window.minsize(500, 500)
window.title("Live Global Weather Forecast")

img = tk.PhotoImage(file='weat1_output.png')
label0 = tk.Label(window, image=img, width=100, height=90)
label0.pack()

label1 = tk.Label(window)
label2 = tk.Label(window)
label3 = tk.Label(window)
label4 = tk.Label(window)
label5 = tk.Label(window)
label6 = tk.Label(window)
label7 = tk.Label(window)
label = tk.Label(window)

entry = tk.Entry(window, width=30, font=("Malgun Gothic", 13, "normal"), justify="center", fg="blue")
entry.focus()
entry.pack(pady=(0,8))

def hide():
    global label1, label2, label3, label4, label5, label6, label7
    label7.pack_forget()
    label6.pack_forget()
    label5.pack_forget()
    label4.pack_forget()
    label3.pack_forget()
    label2.pack_forget()
    label1.pack_forget()
def hide1():
    global label
    label.pack_forget()

def get_city():
    loc_city = entry.get()
    geolocator = Nominatim(user_agent="my_weather_app_1596")
    location = geolocator.geocode(loc_city, addressdetails=True, language="en")
    if location is None:
        hide()
        label.config(text="City not found", font=FONT, fg="red")
        label.pack()
        return False
    else:
        global latitude, longitude, country, address
        address = location.raw['address']
        country = address.get("country", "")
        latitude = location.latitude
        longitude = location.longitude
        return True

def get_weather():
    if not get_city():
        return
    hide1()
    url = f"https://api.weatherbit.io/v2.0/current?lat={latitude}&lon={longitude}&key={api_key}"
    result = requests.get(url)
    if result.status_code == 200:
        weather = result.json()
        temp = weather["data"][0]["temp"]
        feels_like = weather["data"][0]["app_temp"]
        wind_speed = weather["data"][0]["wind_spd"]
        time = weather["data"][0]["ob_time"]
        forecast = weather["data"][0]["weather"]["description"]
        hum = weather["data"][0]["rh"]
        icons = weather["data"][0]["weather"]
        icon_code = icons["icon"]
        icon_path = f"icons/{icon_code}.png"
        image = Image.open(icon_path)
        image = image.resize((45, 45), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(image)
        label7.config(text=f"Current weather forecast for {entry.get()}, {country}", font=FONT, fg="black")
        label7.pack()
        label6.config(text=f"{temp}°C", font=("Malgun Gothic", 30, "normal"))
        label6.pack(pady=0, ipady=0)
        label5.config(text=f"Feels like {feels_like + 0.5}°C", font=FONT)
        label5.pack(pady=0, ipady=0)
        label4.config(text=forecast, image=photo, compound="left", font=("Malgun Gothic", 20, "normal"))
        label4.image = photo
        label4.pack(pady=(0,8))
        label3.config(text=f"Wind speed : {wind_speed} m/s", font=FONT)
        label3.pack()
        label2.config(text=f"Relative humidity : {hum}%", font=FONT)
        label2.pack()
        label1.config(text=f"Last update : {time} UTC", font=("Malgun Gothic",18, "normal"))
        label1.pack(pady=(30,0))
    else:
        hide()
        label.config(text=f"API Error code : {result.status_code}", font=FONT,fg="red")
        label.pack()

button = tk.Button(window, text="Search",font=("Malgun Gothic",12,"normal"),command=get_weather,width=12,bg="light blue",fg="black", borderwidth=0.5, relief="flat", cursor="hand2", activebackground="light blue", activeforeground="black")
button.pack(pady=(0,8))

window.mainloop()