from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.enums import ParseMode
import asyncio
import requests
from VIVAANXMUSIC import app


@app.on_message(filters.command("population"))
async def country_command_handler(client: Client, message: Message):
    if len(message.text.split()) < 2:
        return await message.reply_text(
            "Lütfen geçerli bir ülke kodu girin. Örnek: /population TR"
        )

    country_code = message.text.split(maxsplit=1)[1].strip()
    api_url = f"https://restcountries.com/v3.1/alpha/{country_code}"

    try:
        response = await asyncio.to_thread(requests.get, api_url, timeout=12)
        response.raise_for_status()
        country_info = response.json()

        if country_info:
            country_name = country_info[0].get("name", {}).get("common", "Yok")
            capital = country_info[0].get("capital", ["Yok"])[0]
            population = country_info[0].get("population", "Yok")

            response_text = (
                f"🌍 **Ülke Bilgisi**\n\n"
                f"**Ad:** {country_name}\n"
                f"**Başkent:** {capital}\n"
                f"**Nüfus:** {population:,}"
            )
        else:
            response_text = "❌ Ülke bilgisi alınamadı."

    except requests.exceptions.HTTPError:
        response_text = "❌ Geçersiz ülke kodu. `TR`, `US` gibi geçerli bir ISO kodu kullanın."
    except Exception as err:
        print(f"Hata: {err}")
        response_text = "⚠️ Beklenmeyen bir hata oluştu. Lütfen daha sonra tekrar deneyin."

    await message.reply_text(response_text, parse_mode=ParseMode.MARKDOWN)
