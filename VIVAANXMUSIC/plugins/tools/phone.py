import aiohttp
from pyrogram import filters
from pyrogram.enums import ParseMode
from pyrogram.types import Message

from VIVAANXMUSIC import app

API_KEY = "f66950368a61ebad3cba9b5924b4532d"
API_URL = "http://apilayer.net/api/validate"


@app.on_message(filters.command("phone"))
async def check_phone(_, message: Message):

    if len(message.command) < 2:
        return await message.reply_text(
            "**Lütfen bir telefon numarası yazın.**\n"
            "**Kullanım:** `/phone <number>`",
            parse_mode=ParseMode.MARKDOWN,
        )

    number = message.command[1]

    params = {
        "access_key": API_KEY,
        "number": number,
        "country_code": "",
        "format": 1,
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(API_URL, params=params) as response:
                if response.status != 200:
                    return await message.reply_text(
                        "**Ağ hatası. API'ye ulaşılamıyor.**",
                        parse_mode=ParseMode.MARKDOWN,
                    )

                data = await response.json()

                if not data.get("valid"):
                    return await message.reply_text(
                        "**Geçersiz telefon numarası.**",
                        parse_mode=ParseMode.MARKDOWN,
                    )

                result = (
                    "**Geçerli telefon ayrıntıları:**\n"
                    f"**Numara:** `{number}`\n"
                    f"**Ülke:** `{data.get('country_name', 'Yok')} ({data.get('country_code', 'Yok')})`\n"
                    f"**Konum:** `{data.get('location', 'Yok')}`\n"
                    f"**Operatör:** `{data.get('carrier', 'Yok')}`\n"
                    f"**Hat türü:** `{data.get('line_type', 'Yok')}`"
                )

                return await message.reply_text(result, parse_mode=ParseMode.MARKDOWN)

    except aiohttp.ClientError as e:
        return await message.reply_text(
            f"**Ağ hatası:** `{str(e)}`",
            parse_mode=ParseMode.MARKDOWN,
        )
    except Exception as e:
        return await message.reply_text(
            f"**Bilinmeyen hata:** `{str(e)}`",
            parse_mode=ParseMode.MARKDOWN,
        )
