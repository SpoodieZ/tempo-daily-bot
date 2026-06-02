import json
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from utils import tempo_post, send_telegram

CITY = "Ho Chi Minh City"
WEATHER_URL = "https://openweather.mpp.paywithlocus.com/openweather/current-weather"
AQI_URL = "https://openweather.mpp.paywithlocus.com/openweather/air-quality"
GEO_URL = "https://openweather.mpp.paywithlocus.com/openweather/geocoding"

WEATHER_EMOJI = {
    "Thunderstorm": "⛈", "Drizzle": "🌦", "Rain": "🌧", "Snow": "❄️",
    "Clear": "☀️", "Clouds": "☁️", "Mist": "🌫", "Fog": "🌫",
    "Haze": "🌫", "Dust": "🌪", "Sand": "🌪", "Tornado": "🌪",
}

AQI_LABEL = {1: "Tốt 🟢", 2: "Khá 🟡", 3: "TB 🟠", 4: "Xấu 🔴", 5: "Rất xấu 🟣"}


def main():
    # Current weather
    raw = tempo_post(WEATHER_URL, {"city": CITY, "units": "metric"})
    w = json.loads(raw) if raw.strip().startswith("{") else {}
    # Parse from toon format if needed
    if not w:
        import re
        temp = re.search(r"temp:\s*([\d.]+)", raw)
        feels = re.search(r"feels_like:\s*([\d.]+)", raw)
        humidity = re.search(r"humidity:\s*(\d+)", raw)
        desc = re.search(r"description:\s*(.+)", raw)
        main_w = re.search(r"main:\s*(\w+)", raw)
        wind = re.search(r"speed:\s*([\d.]+)", raw)
        t = temp.group(1) if temp else "?"
        f = feels.group(1) if feels else "?"
        h = humidity.group(1) if humidity else "?"
        d = desc.group(1).strip() if desc else "?"
        m = main_w.group(1) if main_w else ""
        ws = wind.group(1) if wind else "?"
        emoji = WEATHER_EMOJI.get(m, "🌤")
    else:
        t = w.get("main", {}).get("temp", "?")
        f = w.get("main", {}).get("feels_like", "?")
        h = w.get("main", {}).get("humidity", "?")
        d = w.get("weather", [{}])[0].get("description", "?")
        m = w.get("weather", [{}])[0].get("main", "")
        ws = w.get("wind", {}).get("speed", "?")
        emoji = WEATHER_EMOJI.get(m, "🌤")

    # AQI
    aqi_raw = tempo_post(AQI_URL, {"city": CITY})
    aqi_val = 0
    try:
        aqi_data = json.loads(aqi_raw) if aqi_raw.strip().startswith("{") else {}
        aqi_val = aqi_data.get("list", [{}])[0].get("main", {}).get("aqi", 0)
    except Exception:
        import re
        m2 = re.search(r'"aqi":\s*(\d+)', aqi_raw)
        aqi_val = int(m2.group(1)) if m2 else 0

    aqi_text = AQI_LABEL.get(aqi_val, "N/A")

    msg = (
        f"{emoji} <b>Thời tiết TP.HCM - Sáng nay</b>\n\n"
        f"🌡 Nhiệt độ: <b>{t}°C</b> (cảm giác {f}°C)\n"
        f"💧 Độ ẩm: {h}%\n"
        f"💨 Gió: {ws} m/s\n"
        f"🔍 Trời: {d}\n"
        f"🏭 Chất lượng KK: {aqi_text}"
    )
    send_telegram(msg)
    print("Weather sent.")


if __name__ == "__main__":
    main()
