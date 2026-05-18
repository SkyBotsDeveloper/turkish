import os
import tempfile
import inspect
from uuid import uuid4

from PIL import Image
from pyrogram import raw, filters
from pyrogram.errors import StickersetInvalid
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from VIVAANXMUSIC import app
from config import BOT_USERNAME


def _cs_kwargs(is_anim: bool, is_vid: bool) -> dict:
    params = inspect.signature(raw.functions.stickers.CreateStickerSet).parameters
    kw = {}
    if is_anim and "animated" in params:
        kw["animated"] = True
    if is_vid and "videos" in params:
        kw["videos"] = True
    return kw


@app.on_message(filters.command("st") & ~filters.reply)
async def send_by_id(client, message):
    if len(message.command) != 2:
        return await message.reply_text("Kullanım: /st <sticker_id>")
    sid = message.command[1]
    try:
        await client.send_sticker(message.chat.id, sid)
    except Exception as e:
        await message.reply_text(f"Hata: {e}")


@app.on_message(filters.command(["stickerid", "stid"]) & filters.reply)
async def show_ids(_, message):
    st = message.reply_to_message.sticker
    if not st:
        return await message.reply_text("Bir çıkartmaya yanıt verin.")
    await message.reply_text(
        f"Çıkartma ID: `{st.file_id}`\n"
        f"Benzersiz ID: `{st.file_unique_id}`"
    )


@app.on_message(filters.command("stdl") & filters.reply)
async def download_sticker(client, message):
    proc = await message.reply_text("İndiriliyor...")
    st = message.reply_to_message.sticker
    if not st:
        return await proc.edit("Bir çıkartmaya yanıt verin.")
    with tempfile.TemporaryDirectory() as td:
        path = await message.reply_to_message.download(os.path.join(td, "st"))
        if st.is_animated:
            await proc.edit(".tgs gönderiliyor...")
            await client.send_document(message.chat.id, path, caption="Animasyonlu çıkartmanız hazır.")
        elif st.is_video:
            await proc.edit("Video gönderiliyor...")
            await client.send_video(message.chat.id, path, supports_streaming=True, caption="Video çıkartmanız hazır.")
        else:
            await proc.edit("PNG'ye dönüştürülüyor...")
            img = Image.open(path)
            out = f"{path}.png"
            img.save(out, "PNG")
            await client.send_photo(message.chat.id, out, caption="Statik görseliniz hazır.")
    await proc.delete()


@app.on_message(filters.command("packkang") & filters.reply)
async def pack_clone(client, message):
    proc = await message.reply_text("Paket klonlanıyor...")
    st = message.reply_to_message.sticker
    if not st:
        return await proc.edit("Bir çıkartmaya yanıt verin.")
    if not st.set_name:
        return await proc.edit("Bu çıkartma herkese açık bir pakete ait değil.")
    try:
        sset = await client.invoke(
            raw.functions.messages.GetStickerSet(
                stickerset=raw.types.InputStickerSetShortName(short_name=st.set_name), hash=0
            )
        )
        title = message.command[1] if len(message.command) > 1 else f"{message.from_user.first_name} paketi"
        short = f"pack_{uuid4().hex[:8]}_by_{BOT_USERNAME}"
        items = []
        for doc in sset.documents:
            emoji = next((a.alt for a in doc.attributes if isinstance(a, raw.types.DocumentAttributeSticker)), "🤔")
            items.append(
                raw.types.InputStickerSetItem(
                    document=raw.types.InputDocument(
                        id=doc.id, access_hash=doc.access_hash, file_reference=doc.file_reference
                    ),
                    emoji=emoji
                )
            )
        await client.invoke(
            raw.functions.stickers.CreateStickerSet(
                user_id=await client.resolve_peer(message.from_user.id),
                title=title,
                short_name=short,
                stickers=items,
                **_cs_kwargs(st.is_animated, st.is_video)
            )
        )
        await proc.edit(
            f"{len(items)} çıkartma klonlandı!",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Paketi görüntüle", url=f"https://t.me/addstickers/{short}")]]),
        )
    except StickersetInvalid:
        await proc.edit("Geçersiz çıkartma seti.")
    except Exception as e:
        await proc.edit(f"Hata: {e}")
