from pyrogram import Client, filters, enums
from pyrogram.types import Message
from datetime import datetime
import asyncio
from config import BOT_USERNAME
from VIVAANXMUSIC import app
import requests

DAY_NAMES = {
    "Monday": "Pazartesi",
    "Tuesday": "Salı",
    "Wednesday": "Çarşamba",
    "Thursday": "Perşembe",
    "Friday": "Cuma",
    "Saturday": "Cumartesi",
    "Sunday": "Pazar",
}


@app.on_message(filters.command("write"))
async def handwrite(_, message: Message):
    if message.reply_to_message and message.reply_to_message.text:
        text = message.reply_to_message.text
    elif len(message.command) > 1:
        text = message.text.split(None, 1)[1]
    else:
        return await message.reply_text(
            "❌ Yazılacak bir metin girin.\n\n`/write mesajınız` kullanın veya bir mesaja yanıt verin.",
            parse_mode=enums.ParseMode.MARKDOWN
        )

    msg = await message.reply_text("✍️ Lütfen bekleyin...\nMetniniz yazılıyor...")

    try:
        response = await asyncio.to_thread(
            requests.get,
            "https://apis.xditya.me/write",
            params={"text": text},
            timeout=20,
        )
        if response.status_code != 200:
            raise Exception("API hatası")
        image_url = response.url
    except Exception:
        return await msg.edit(
            "❌ El yazısı metin oluşturulamadı. Daha sonra tekrar deneyin.",
            parse_mode=enums.ParseMode.MARKDOWN
        )

    caption = (
        f"📝 Başarılı!\n\n"
        f"✨ Yazan: [Vivaan](https://t.me/{BOT_USERNAME})\n"
        f"🥀 İsteyen: {message.from_user.mention}"
    )

    await msg.delete()
    await message.reply_photo(photo=image_url, caption=caption)


@app.on_message(filters.command("day"))
async def date_to_day_command(client: Client, message: Message):
    if len(message.command) < 2:
        return await message.reply_text(
            "❌ Lütfen şu biçimde bir tarih girin: `/day 1947-08-15`",
            parse_mode=enums.ParseMode.MARKDOWN
        )

    input_date = message.command[1].strip()
    try:
        date_object = datetime.strptime(input_date, "%Y-%m-%d")
        day_of_week = DAY_NAMES.get(date_object.strftime("%A"), date_object.strftime("%A"))

        await message.reply_text(
            f"📆 `{input_date}` tarihinin haftanın günü: **{day_of_week}**.",
            parse_mode=enums.ParseMode.MARKDOWN
        )
    except ValueError:
        await message.reply_text(
            "❌ Geçersiz tarih biçimi. Lütfen şunu kullanın: `/day YYYY-MM-DD`",
            parse_mode=enums.ParseMode.MARKDOWN
        )
