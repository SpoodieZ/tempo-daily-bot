import json
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from utils import tempo_post, send_telegram

WEATHER_URL = "https://openweather.mpp.paywithlocus.com/openweather/current-weather"
AQI_URL = "https://openweather.mpp.paywithlocus.com/openweather/air-quality"

# Ho Chi Minh City coordinates
LAT = 10.8231
LON = 106.6297

WEATHER_EMOJI = {
    "Thunderstorm": "⛈", "Drizzle": "🌦", "Rain": "🌧", "Snow": "❄️",
    "Clear": "☀️", "Clouds": "☁️", "Mist": "🌫", "Fog": "🌫",
    "Haze": "🌫", "Dust": "🌪", "Tornado": "🌪",
}

AQI_LABEL = {1: "Tốt 🟢", 2: "Khá 🟡", 3: "Trung bình 🟠", 4: "Xấu 🔴", 5: "Rất xấu 🟣"}


def main():
    raw = tempo_post(WEATHER_URL, {"lat": LAT, "lon": LON, "units": "metric"})
    w = json.loads(raw)["data"]

    temp = round(w["main"]["temp"])
    feels = round(w["main"]["feels_like"])
    humidity = w["main"]["humidity"]
    desc = w["weather"][0]["description"].capitalize()
    main_w = w["weather"][0]["main"]
    wind = w["wind"]["speed"]
    emoji = WEATHER_EMOJI.get(main_w, "🌤")

    aqi_raw = tempo_post(AQI_URL, {"lat": LAT, "lon": LON})
    aqi_data = json.loads(aqi_raw)["data"]
    aqi_val = aqi_data["list"][0]["main"]["aqi"]
    aqi_text = AQI_LABEL.get(aqi_val, "N/A")

    msg = (
        f"{emoji} <b>Thời tiết TP.HCM sáng nay</b>\n\n"
        f"🌡 Nhiệt độ: <b>{temp}°C</b> (cảm giác {feels}°C)\n"
        f"💧 Độ ẩm: {humidity}%\n"
        f"💨 Gió: {wind} m/s\n"
        f"🔍 Bầu trời: {desc}\n"
        f"🏭 Chất lượng không khí: {aqi_text}"
    )
    send_telegram(msg)
    print("Weather sent.")


if __name__ == "__main__":
    main()
