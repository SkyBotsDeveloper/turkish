from pyrogram import filters
from pyrogram.enums import ChatType
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from VIVAANXMUSIC import app
from VIVAANXMUSIC.utils.admin_filters import admin_filter

# ------------------- Utility Functions ------------------- #

def is_group(message: Message) -> bool:
    return message.chat.type not in (ChatType.PRIVATE, ChatType.BOT)

async def has_permission(user_id: int, chat_id: int, permission: str) -> bool:
    try:
        member = await app.get_chat_member(chat_id, user_id)
        return bool(getattr(getattr(member, "privileges", None), permission, False) or getattr(member, "status", "") in ("creator",))
    except Exception:
        return False

def _view_btn(msg: Message):
    try:
        return InlineKeyboardMarkup([[InlineKeyboardButton("📝 Mesajı Gör", url=msg.link)]])
    except Exception:
        return None

# ------------------- Pin Message ------------------- #

@app.on_message(filters.command("pin") & admin_filter)
async def pin(_, message: Message):
    if not is_group(message):
        return await message.reply_text("**Bu komut yalnızca gruplarda çalışır!**")

    if not message.reply_to_message:
        return await message.reply_text("**Sabitlemek için bir mesaja yanıt verin!**")

    if not await has_permission(message.from_user.id, message.chat.id, "can_pin_messages"):
        return await message.reply_text("**Mesaj sabitleme yetkiniz yok.**")

    try:
        await message.reply_to_message.pin()
        await message.reply_text(
            f"**Mesaj başarıyla sabitlendi!**\n\n**Sohbet:** {message.chat.title}\n**Yönetici:** {message.from_user.mention}",
            reply_markup=_view_btn(message.reply_to_message)
        )
    except Exception as e:
        await message.reply_text(f"**Mesaj sabitlenemedi:**\n`{e}`")

# ------------------- Unpin Message ------------------- #

@app.on_message(filters.command("unpin") & admin_filter)
async def unpin(_, message: Message):
    if not is_group(message):
        return await message.reply_text("**Bu komut yalnızca gruplarda çalışır!**")

    if not message.reply_to_message:
        return await message.reply_text("**Sabitlemeyi kaldırmak için bir mesaja yanıt verin!**")

    if not await has_permission(message.from_user.id, message.chat.id, "can_pin_messages"):
        return await message.reply_text("**Mesaj sabitlemesini kaldırma yetkiniz yok.**")

    try:
        await message.reply_to_message.unpin()
        await message.reply_text(
            f"**Mesaj sabitlemesi başarıyla kaldırıldı!**\n\n**Sohbet:** {message.chat.title}\n**Yönetici:** {message.from_user.mention}",
            reply_markup=_view_btn(message.reply_to_message)
        )
    except Exception as e:
        await message.reply_text(f"**Mesaj sabitlemesi kaldırılamadı:**\n`{e}`")

# ------------------- Set / Remove Photo, Title, Description ------------------- #

@app.on_message(filters.command("setphoto") & admin_filter)
async def set_photo(_, message: Message):
    if not is_group(message):
        return await message.reply_text("**Bu komut yalnızca gruplarda çalışır!**")
    if not message.reply_to_message:
        return await message.reply_text("**Bir fotoğrafa veya görsel belgeye yanıt verin.**")
    if not await has_permission(message.from_user.id, message.chat.id, "can_change_info"):
        return await message.reply_text("**Grup bilgisini değiştirme yetkiniz yok.**")

    target = message.reply_to_message
    file_id = None

    if getattr(target, "photo", None):
        file_id = target.photo.file_id
    elif getattr(target, "document", None) and getattr(target.document, "mime_type", ""):
        if target.document.mime_type.startswith("image/"):
            file_id = target.document.file_id

    if not file_id:
        return await message.reply_text("**Lütfen bir görsele yanıt verin (fotoğraf veya görsel belge).**")

    try:
        await app.set_chat_photo(chat_id=message.chat.id, photo=file_id)
        await message.reply_text(f"**Grup fotoğrafı başarıyla güncellendi!**\n{message.from_user.mention} tarafından")
    except Exception as e:
        await message.reply_text(f"**Fotoğraf ayarlanamadı:**\n`{e}`")

@app.on_message(filters.command("removephoto") & admin_filter)
async def remove_photo(_, message: Message):
    if not is_group(message):
        return await message.reply_text("**Bu komut yalnızca gruplarda çalışır!**")
    if not await has_permission(message.from_user.id, message.chat.id, "can_change_info"):
        return await message.reply_text("**Grup bilgisini değiştirme yetkiniz yok.**")
    try:
        await app.delete_chat_photo(message.chat.id)
        await message.reply_text(f"**Grup fotoğrafı kaldırıldı!**\n{message.from_user.mention} tarafından")
    except Exception as e:
        await message.reply_text(f"**Fotoğraf kaldırılamadı:**\n`{e}`")

@app.on_message(filters.command("settitle") & admin_filter)
async def set_title(_, message: Message):
    if not is_group(message):
        return await message.reply_text("**Bu komut yalnızca gruplarda çalışır!**")
    if not await has_permission(message.from_user.id, message.chat.id, "can_change_info"):
        return await message.reply_text("**Grup bilgisini değiştirme yetkiniz yok.**")

    title = None
    if len(message.command) > 1:
        title = message.text.split(None, 1)[1].strip()
    elif message.reply_to_message and getattr(message.reply_to_message, "text", None):
        title = message.reply_to_message.text.strip()

    if not title:
        return await message.reply_text("**Lütfen yeni bir başlık girin.**")

    try:
        await message.chat.set_title(title)
        await message.reply_text(f"**Grup adı şu şekilde değiştirildi:** {title}\n{message.from_user.mention} tarafından")
    except Exception as e:
        await message.reply_text(f"**Başlık ayarlanamadı:**\n`{e}`")


@app.on_message(filters.command("setdiscription") & admin_filter)
async def set_description(_, message: Message):
    if not is_group(message):
        return await message.reply_text("**Bu komut yalnızca gruplarda çalışır!**")
    if not await has_permission(message.from_user.id, message.chat.id, "can_change_info"):
        return await message.reply_text("**Grup bilgisini değiştirme yetkiniz yok.**")

    desc = None
    if len(message.command) > 1:
        desc = message.text.split(None, 1)[1].strip()
    elif message.reply_to_message and getattr(message.reply_to_message, "text", None):
        desc = message.reply_to_message.text.strip()

    if not desc:
        return await message.reply_text("**Lütfen yeni bir açıklama girin.**")

    try:
        await message.chat.set_description(desc)
        await message.reply_text(f"**Grup açıklaması güncellendi!**\n{message.from_user.mention} tarafından")
    except Exception as e:
        await message.reply_text(f"**Açıklama ayarlanamadı:**\n`{e}`")
