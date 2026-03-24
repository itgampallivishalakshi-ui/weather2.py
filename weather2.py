import requests
import matplotlib.pyplot as plt

url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&hourly=temperature_2m,relative_humidity_2m"

response = requests.get(url)
data = response.json()

times = data['hourly']['time'][:10]
temps = data['hourly']['temperature_2m'][:10]
humidity = data['hourly']['relative_humidity_2m'][:10]

plt.figure()

plt.subplot(2,1,1)
plt.plot(times, temps, marker='o')
plt.title("Temperature")
plt.xticks(rotation=45)

plt.subplot(2,1,2)
plt.plot(times, humidity, marker='o')
plt.title("Humidity")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
