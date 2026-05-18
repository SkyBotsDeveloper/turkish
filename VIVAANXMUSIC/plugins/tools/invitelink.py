import os

from pyrogram import Client, filters
from pyrogram.errors import ChannelInvalid, ChannelPrivate, FloodWait
from pyrogram.types import Message

from VIVAANXMUSIC import app
from VIVAANXMUSIC.misc import SUDOERS


@app.on_message(filters.command("givelink"))
async def give_link_command(client: Client, message: Message):
    try:
        link = await app.export_chat_invite_link(message.chat.id)
        await message.reply_text(
            f"**`{message.chat.title}` için davet bağlantısı:**\n{link}"
        )
    except Exception as e:
        await message.reply_text(f"Bağlantı oluşturulamadı:\n`{e}`")


@app.on_message(
    filters.command(["link", "invitelink"], prefixes=["/", "!", ".", "#", "?"])
    & SUDOERS
)
async def link_command_handler(client: Client, message: Message):
    if len(message.command) != 2:
        return await message.reply("**Kullanım:** `/link <grup_id>`")

    group_id = message.command[1]
    file_name = f"group_info_{group_id}.txt"

    try:
        chat = await client.get_chat(int(group_id))
        if not chat:
            return await message.reply("**Grup bilgisi alınamadı.**")

        try:
            invite_link = await client.export_chat_invite_link(chat.id)
        except (ChannelInvalid, ChannelPrivate):
            return await message.reply(
                "**Bu grup veya kanala erişim iznim yok.**"
            )
        except FloodWait as e:
            return await message.reply(
                f"**Hız sınırı:** `{e.value}` saniye bekleyin."
            )

        group_data = {
            "id": chat.id,
            "type": str(chat.type),
            "title": chat.title,
            "members_count": chat.members_count,
            "description": chat.description,
            "invite_link": invite_link,
            "is_verified": chat.is_verified,
            "is_restricted": chat.is_restricted,
            "is_creator": chat.is_creator,
            "is_scam": chat.is_scam,
            "is_fake": chat.is_fake,
            "dc_id": chat.dc_id,
            "has_protected_content": chat.has_protected_content,
        }

        with open(file_name, "w", encoding="utf-8") as file:
            for key, value in group_data.items():
                file.write(f"{key}: {value}\n")

        await client.send_document(
            chat_id=message.chat.id,
            document=file_name,
            caption=(
                f"**`{chat.title}` için grup bilgisi**\n"
                f"**Hazırlayan:** @{app.username}"
            ),
        )

    except ValueError:
        await message.reply("**Geçersiz grup ID. Lütfen geçerli bir grup ID yazın.**")
    except Exception as e:
        await message.reply_text(f"**Hata:**\n`{str(e)}`")

    finally:
        if os.path.exists(file_name):
            os.remove(file_name)
