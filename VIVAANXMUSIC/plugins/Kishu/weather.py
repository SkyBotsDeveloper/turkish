import html

import httpx
from pyrogram import Client, enums, filters
from pyrogram.types import Message

from VIVAANXMUSIC import app


timeout = httpx.Timeout(20.0)
http = httpx.AsyncClient(http2=True, timeout=timeout, trust_env=False)

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


async def close_weather_http_client() -> None:
    if not http.is_closed:
        await http.aclose()


def weather_code_to_text(code: int | None) -> str:
    mapping = {
        0: "Açık hava",
        1: "Genelde açık",
        2: "Parçalı bulutlu",
        3: "Kapalı",
        45: "Sis",
        48: "Kırağılı sis",
        51: "Hafif çisenti",
        53: "Orta çisenti",
        55: "Yoğun çisenti",
        56: "Hafif dondurucu çisenti",
        57: "Yoğun dondurucu çisenti",
        61: "Hafif yağmur",
        63: "Orta yağmur",
        65: "Şiddetli yağmur",
        66: "Hafif dondurucu yağmur",
        67: "Şiddetli dondurucu yağmur",
        71: "Hafif kar yağışı",
        73: "Orta kar yağışı",
        75: "Yoğun kar yağışı",
        77: "Kar taneleri",
        80: "Hafif sağanak",
        81: "Orta sağanak",
        82: "Şiddetli sağanak",
        85: "Hafif kar sağanağı",
        86: "Yoğun kar sağanağı",
        95: "Gök gürültülü fırtına",
        96: "Hafif dolulu gök gürültülü fırtına",
        99: "Yoğun dolulu gök gürültülü fırtına",
    }
    return mapping.get(code, "Bilinmiyor")


def format_location(result: dict) -> str:
    parts = [result.get("name"), result.get("admin1"), result.get("country")]
    return ", ".join(part for part in parts if part)


@app.on_message(filters.command("weather"))
async def weather_command(client: Client, message: Message):
    if len(message.command) == 1:
        return await message.reply_text(
            "<b>Kullanım:</b> <code>/weather şehir</code>\nÖrnek: <code>/weather istanbul</code>",
            parse_mode=enums.ParseMode.HTML,
        )

    query = message.text.split(maxsplit=1)[1].strip()

    try:
        geo_response = await http.get(
            GEOCODING_URL,
            params={
                "name": query,
                "count": 1,
                "language": "tr",
                "format": "json",
            },
        )
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        results = geo_data.get("results") or []

        if not results:
            return await message.reply_text(
                "Konum bulunamadı. Lütfen farklı bir şehir deneyin.",
                parse_mode=enums.ParseMode.HTML,
            )

        place = results[0]
        weather_response = await http.get(
            WEATHER_URL,
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": (
                    "temperature_2m,relative_humidity_2m,apparent_temperature,"
                    "wind_speed_10m,weather_code"
                ),
                "timezone": "auto",
            },
        )
        weather_response.raise_for_status()
        current = weather_response.json().get("current") or {}

        if not current:
            return await message.reply_text(
                "Hava durumu verisi şu anda kullanılamıyor.",
                parse_mode=enums.ParseMode.HTML,
            )

        location_name = html.escape(format_location(place))
        condition = html.escape(weather_code_to_text(current.get("weather_code")))
        weather_text = (
            f"<b>{location_name}</b> 🌍\n\n"
            f"🌡️ <b>Sıcaklık:</b> <code>{current.get('temperature_2m', 'Yok')} °C</code>\n"
            f"🥵 <b>Hissedilen:</b> <code>{current.get('apparent_temperature', 'Yok')} °C</code>\n"
            f"💧 <b>Nem:</b> <code>{current.get('relative_humidity_2m', 'Yok')}%</code>\n"
            f"💨 <b>Rüzgar:</b> <code>{current.get('wind_speed_10m', 'Yok')} km/h</code>\n"
            f"☁️ <b>Durum:</b> <i>{condition}</i>"
        )

        await message.reply_text(weather_text, parse_mode=enums.ParseMode.HTML)
    except httpx.HTTPError:
        await message.reply_text(
            "Hava durumu alınırken hata oluştu. Lütfen daha sonra tekrar deneyin.",
            parse_mode=enums.ParseMode.HTML,
        )
