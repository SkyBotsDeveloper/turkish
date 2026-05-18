from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.enums import ParseMode
from VIVAANXMUSIC import app
import httpx

BORED_API_URL = "https://apis.scrimba.com/bored/api/activity"

@app.on_message(filters.command("bored"))
async def bored_command(client: Client, message: Message):
    try:
        async with httpx.AsyncClient(timeout=10.0) as http:
            response = await http.get(BORED_API_URL)

        if response.status_code != 200:
            return await message.reply_text(
                "❌ Eğlenceli bir etkinlik alınamadı. Daha sonra tekrar deneyin.",
            )

        data = response.json()
        activity = data.get("activity")

        if activity:
            await message.reply_text(
                f"😐 **Sıkıldın mı?**\n\n🎯 **Bunu dene:** `{activity}`",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await message.reply_text("🤷 Etkinlik bulunamadı.")

    except Exception as e:
        print(f"Bored API error: {e}")
        await message.reply_text(
            "⚠️ Etkinlik önerisi alınırken bir şeyler ters gitti.",
        )
