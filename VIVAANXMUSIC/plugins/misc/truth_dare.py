from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.enums import ParseMode
import httpx
from VIVAANXMUSIC import app

TRUTH_API = "https://api.truthordarebot.xyz/v1/truth"
DARE_API = "https://api.truthordarebot.xyz/v1/dare"


@app.on_message(filters.command("truth"))
async def get_truth(client: Client, message: Message):
    try:
        async with httpx.AsyncClient(timeout=10.0) as http:
            res = await http.get(TRUTH_API)
        if res.status_code == 200:
            question = res.json().get("question", "Soru bulunamadı.")
            await message.reply_text(
                f"🔎 **Doğruluk:**\n\n{question}",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await message.reply_text("❌ Doğruluk sorusu alınamadı.")
    except Exception as e:
        print(f"Truth error: {e}")
        await message.reply_text("⚠️ Doğruluk sorusu alınırken hata oluştu.")


@app.on_message(filters.command("dare"))
async def get_dare(client: Client, message: Message):
    try:
        async with httpx.AsyncClient(timeout=10.0) as http:
            res = await http.get(DARE_API)
        if res.status_code == 200:
            question = res.json().get("question", "Soru bulunamadı.")
            await message.reply_text(
                f"🎯 **Cesaret:**\n\n{question}",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            await message.reply_text("❌ Cesaret sorusu alınamadı.")
    except Exception as e:
        print(f"Dare error: {e}")
        await message.reply_text("⚠️ Cesaret sorusu alınırken hata oluştu.")
