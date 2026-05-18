import os

from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

from VIVAANXMUSIC import app
from VIVAANXMUSIC.utils.file_upload import upload_file_with_fallbacks


@app.on_message(filters.command(["tgm", "tgt", "telegraph"]))
async def telegraph_handler(_, message: Message):
    if not message.reply_to_message or not (
        message.reply_to_message.photo
        or message.reply_to_message.video
        or message.reply_to_message.document
    ):
        return await message.reply_text(
            "**Yüklemek için bir görsel, video veya belgeye yanıt verin.**"
        )

    media = message.reply_to_message
    file = media.photo or media.video or media.document

    if getattr(file, "file_size", 0) and file.file_size > 200 * 1024 * 1024:
        return await message.reply_text("**Dosya çok büyük. En fazla 200 MB olabilir.**")

    status = await message.reply("**Medyanız indiriliyor...**")
    local_path = None

    try:
        local_path = await media.download()
        await status.edit("**Telegraph'a yükleniyor...**")
        result = await upload_file_with_fallbacks(local_path)

        if result.ok:
            await status.edit(
                "**Başarıyla yüklendi!**\n"
                f"[Görüntülemek için tıkla]({result.url})",
                reply_markup=InlineKeyboardMarkup(
                    [[InlineKeyboardButton("Telegraph'ı Aç", url=result.url)]]
                ),
            )
        else:
            await status.edit(f"**Yükleme başarısız:**\n`{result.error}`")

    except Exception as exc:
        await status.edit(f"**Medya işlenemedi:**\n`{exc}`")

    finally:
        if local_path and os.path.exists(local_path):
            os.remove(local_path)
