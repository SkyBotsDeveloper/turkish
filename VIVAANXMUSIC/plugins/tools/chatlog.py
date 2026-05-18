import asyncio
import random
import urllib.parse
from typing import Optional

from pyrogram import errors, filters, types
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

from config import LOGGER_ID
from VIVAANXMUSIC import app

BOT_INFO: Optional[types.User] = None
BOT_ID: Optional[int] = None

PHOTOS = [
    "https://files.catbox.moe/h9303i.png",
    "https://files.catbox.moe/h9303i.png",
    "https://files.catbox.moe/h9303i.png",
    "https://files.catbox.moe/h9303i.png",
    "https://files.catbox.moe/h9303i.png",
]


def _is_valid_url(url: Optional[str]) -> bool:
    if not url:
        return False
    try:
        parsed = urllib.parse.urlparse(url.strip())
        return parsed.scheme in ("http", "https", "tg") and (
            parsed.netloc or parsed.path
        )
    except Exception:
        return False


async def _ensure_bot_info() -> None:
    global BOT_INFO, BOT_ID
    if BOT_INFO is None:
        try:
            BOT_INFO = await app.get_me()
            BOT_ID = BOT_INFO.id
        except Exception as e:
            print(f"Bot bilgisi alınamadı: {e}")


async def safe_send_photo(chat_id, photo, caption, reply_markup=None, max_retries=3):
    for attempt in range(max_retries):
        try:
            return await app.send_photo(
                chat_id=chat_id,
                photo=photo,
                caption=caption,
                reply_markup=reply_markup,
            )
        except errors.FloodWait as e:
            await asyncio.sleep(e.value + 1)
        except errors.ButtonUrlInvalid:
            return await app.send_photo(chat_id=chat_id, photo=photo, caption=caption)
        except Exception as e:
            if attempt == max_retries - 1:
                print(f"{max_retries} denemeden sonra fotoğraf gönderilemedi: {e}")
                raise
            await asyncio.sleep(1)


@app.on_message(filters.new_chat_members)
async def join_watcher(_, message: Message):
    try:
        await _ensure_bot_info()
        if BOT_INFO is None or BOT_ID is None:
            return

        chat = message.chat
        try:
            invite_link = await app.export_chat_invite_link(chat.id)
        except Exception:
            invite_link = None

        for member in message.new_chat_members:
            if member.id != BOT_ID:
                continue

            member_count = "?"
            try:
                member_count = await app.get_chat_members_count(chat.id)
            except errors.FloodWait as fw:
                await asyncio.sleep(fw.value + 1)
                member_count = await app.get_chat_members_count(chat.id)
            except Exception:
                pass

            chat_username = chat.username if chat.username else "Özel"
            added_by = message.from_user.mention if message.from_user else "Bilinmiyor"
            caption = (
                "**Müzik botu yeni bir gruba eklendi**\n\n"
                f"**Sohbet adı:** `{chat.title}`\n"
                f"**Sohbet ID:** `{chat.id}`\n"
                f"**Sohbet kullanıcı adı:** @{chat_username}\n"
                f"**Sohbet bağlantısı:** [buraya tıkla]({invite_link or 'https://t.me/'})\n"
                f"**Grup üyesi:** `{member_count}`\n"
                f"**Ekleyen:** {added_by}"
            )

            reply_markup = None
            if _is_valid_url(invite_link):
                reply_markup = InlineKeyboardMarkup(
                    [[InlineKeyboardButton("Grubu Gör", url=invite_link.strip())]]
                )

            await safe_send_photo(
                LOGGER_ID,
                photo=random.choice(PHOTOS),
                caption=caption,
                reply_markup=reply_markup,
            )
    except Exception as e:
        print(f"join_watcher içinde hata: {e}")


@app.on_message(filters.left_chat_member)
async def on_left_chat_member(_, message: Message):
    try:
        await _ensure_bot_info()
        if BOT_INFO is None or BOT_ID is None:
            return

        if message.left_chat_member.id != BOT_ID:
            return

        remover = message.from_user.mention if message.from_user else "**Bilinmeyen kullanıcı**"
        chat = message.chat

        text = (
            "**#gruptan_ayrıldı**\n\n"
            f"**Sohbet adı:** `{chat.title}`\n"
            f"**Sohbet ID:** `{chat.id}`\n"
            f"**Kaldıran:** {remover}\n"
            f"**Bot:** @{BOT_INFO.username}"
        )

        max_retries = 3
        for attempt in range(max_retries):
            try:
                await app.send_message(LOGGER_ID, text)
                break
            except errors.FloodWait as e:
                await asyncio.sleep(e.value + 1)
            except Exception as e:
                if attempt == max_retries - 1:
                    print(
                        f"{max_retries} denemeden sonra ayrılma mesajı gönderilemedi: {e}"
                    )
    except Exception as e:
        print(f"on_left_chat_member içinde hata: {e}")
