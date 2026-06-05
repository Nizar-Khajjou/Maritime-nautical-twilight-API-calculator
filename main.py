import requests
from datetime import datetime

#Cadiz, Spain
MY_LAT=36.529739
MY_LONG=-6.292650
parameters = {
    "lat":MY_LAT,
    "lng":MY_LONG,
    "formatted": 1,
}
response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunset = data["results"]["sunset"]
sunrise = data["results"]["sunrise"]
solar_noon = data["results"]["solar_noon"]
day_lenght= data["results"]["day_length"]
civil_twilight_begin = data["results"]["civil_twilight_begin"]
civil_twilight_end = data["results"]["civil_twilight_end"]
nautical_twilight_begin = data["results"]["nautical_twilight_begin"]
nautical_twilight_end = data["results"]["nautical_twilight_end"]
astronomical_twilight_begin = data["results"]["astronomical_twilight_begin"]
astronomical_twilight_end = data["results"]["astronomical_twilight_end"]
sunrise_clean = datetime.strptime(sunrise, "%I:%M:%S %p").strftime("%H:%M")
sunset_clean = datetime.strptime(sunset, "%I:%M:%S %p").strftime("%H:%M")
print((f"At this location, the sun rises at {sunrise_clean} AM and sets at {sunset_clean} PM, with solar noon occurring at {solar_noon}, giving a total day length of {day_lenght}.\nCivil twilight begins at {civil_twilight_begin} and ends at {civil_twilight_end}, marking the period of usable natural light before full sunrise and after sunset.\nNautical twilight starts at {nautical_twilight_begin} and ends at {nautical_twilight_end}, which is useful for marine navigation when the horizon is still faintly visible.\nAstronomical twilight begins at {astronomical_twilight_begin} and ends at {astronomical_twilight_end}, representing the darkest pre-dawn and post-sunset periods before the sky becomes fully dark for most practical purposes.")
)