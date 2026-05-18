from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message
from unidecode import unidecode

from VIVAANXMUSIC import app
from VIVAANXMUSIC.misc import SUDOERS
from VIVAANXMUSIC.utils.database import (
    get_active_chats,
    get_active_video_chats,
    remove_active_chat,
    remove_active_video_chat,
)


@app.on_message(filters.command(["activevc", "activevoice", "vc"]) & SUDOERS)
async def activevc(_, message: Message):
    mystic = await message.reply_text("Aktif sesli sohbet listesi alınıyor...")
    served_chats = await get_active_chats()
    text = ""
    j = 0
    for x in served_chats:
        try:
            chat = await app.get_chat(x)
            title = unidecode(chat.title).upper()
            link = (
                f"<a href=https://t.me/{chat.username}>{title}</a>"
                if chat.username
                else title
            )
            text += f"<b>{j + 1}.</b> {link}\n"
            j += 1
        except Exception:
            await remove_active_chat(x)
    if not text:
        await mystic.edit_text(f"{app.mention} üzerinde aktif sesli sohbet yok.")
    else:
        await mystic.edit_text(
            f"<b>Şu anda aktif olan sesli sohbetler:</b>\n\n{text}",
            disable_web_page_preview=True,
        )


@app.on_message(filters.command(["activev", "activevideo", "avc"]) & SUDOERS)
async def activevi_(_, message: Message):
    mystic = await message.reply_text("Aktif görüntülü sohbet listesi alınıyor...")
    served_chats = await get_active_video_chats()
    text = ""
    j = 0
    for x in served_chats:
        try:
            chat = await app.get_chat(x)
            title = unidecode(chat.title).upper()
            link = (
                f"<a href=https://t.me/{chat.username}>{title}</a>"
                if chat.username
                else title
            )
            text += f"<b>{j + 1}.</b> {link} [<code>{x}</code>]\n"
            j += 1
        except Exception:
            await remove_active_video_chat(x)
    if not text:
        await mystic.edit_text(f"{app.mention} üzerinde aktif görüntülü sohbet yok.")
    else:
        await mystic.edit_text(
            f"<b>Şu anda aktif olan görüntülü sohbetler:</b>\n\n{text}",
            disable_web_page_preview=True,
        )


@app.on_message(filters.command(["ac", "av"]) & SUDOERS)
async def active_count(client: Client, message: Message):
    ac_audio = str(len(await get_active_chats()))
    ac_video = str(len(await get_active_video_chats()))
    await message.reply_text(
        f"<b><u>Aktif sohbet bilgisi</u></b>:\n\n"
        f"Sesli: {ac_audio}\n"
        f"Görüntülü: {ac_video}",
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("Kapat", callback_data="close")]]
        ),
    )
