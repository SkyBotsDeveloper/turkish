from pyrogram import filters
from pyrogram.types import Message

from VIVAANXMUSIC import app
from VIVAANXMUSIC.mongo.pretenderdb import (
    add_userdata,
    check_pretender,
    get_userdata,
    impo_off,
    impo_on,
    usr_data,
)
from VIVAANXMUSIC.utils.admin_filters import admin_filter


@app.on_message(filters.group & ~filters.bot & ~filters.via_bot, group=69)
async def chk_usr(_, message: Message):
    if message.sender_chat or not await check_pretender(message.chat.id):
        return
    if not await usr_data(message.from_user.id):
        return await add_userdata(
            message.from_user.id,
            message.from_user.username,
            message.from_user.first_name,
            message.from_user.last_name,
        )
    usernamebefore, first_name, lastname_before = await get_userdata(
        message.from_user.id
    )
    msg = ""
    if (
        usernamebefore != message.from_user.username
        or first_name != message.from_user.first_name
        or lastname_before != message.from_user.last_name
    ):
        msg += f"""
**Taklitçi kullanıcı algılandı**
━━━━━━━━━━━━━━━
**Ad:** {message.from_user.mention}
**Kullanıcı ID:** {message.from_user.id}
━━━━━━━━━━━━━━━
"""
    if usernamebefore != message.from_user.username:
        usernamebefore = f"@{usernamebefore}" if usernamebefore else "KULLANICI ADI YOK"
        usernameafter = (
            f"@{message.from_user.username}"
            if message.from_user.username
            else "KULLANICI ADI YOK"
        )
        msg += """
**Kullanıcı adı değişti**
━━━━━━━━━━━━━━━
**Önce:** {bef}
**Sonra:** {aft}
━━━━━━━━━━━━━━━
""".format(bef=usernamebefore, aft=usernameafter)
        await add_userdata(
            message.from_user.id,
            message.from_user.username,
            message.from_user.first_name,
            message.from_user.last_name,
        )
    if first_name != message.from_user.first_name:
        msg += """
**Ad değişti**
━━━━━━━━━━━━━━━
**Önce:** {bef}
**Sonra:** {aft}
━━━━━━━━━━━━━━━
""".format(
            bef=first_name, aft=message.from_user.first_name
        )
        await add_userdata(
            message.from_user.id,
            message.from_user.username,
            message.from_user.first_name,
            message.from_user.last_name,
        )
    if lastname_before != message.from_user.last_name:
        lastname_before = lastname_before or "SOYADI YOK"
        lastname_after = message.from_user.last_name or "SOYADI YOK"
        msg += """
**Soyadı değişti**
━━━━━━━━━━━━━━━
**Önce:** {bef}
**Sonra:** {aft}
━━━━━━━━━━━━━━━
""".format(
            bef=lastname_before, aft=lastname_after
        )
        await add_userdata(
            message.from_user.id,
            message.from_user.username,
            message.from_user.first_name,
            message.from_user.last_name,
        )
    if msg != "":
        await message.reply_photo("https://files.catbox.moe/22oahi.jpg", caption=msg)


@app.on_message(
    filters.group
    & filters.command("imposter")
    & ~filters.bot
    & ~filters.via_bot
    & admin_filter
)
async def set_mataa(_, message: Message):
    if len(message.command) == 1:
        return await message.reply(
            "Taklitçi kullanıcı algılaması. **Kullanım:** `/imposter enable|disable`"
        )
    if message.command[1] == "enable":
        cekset = await impo_on(message.chat.id)
        if cekset:
            await message.reply("**Taklitçi modu zaten açık.**")
        else:
            await impo_on(message.chat.id)
            await message.reply(
                f"**Taklitçi modu başarıyla açıldı:** {message.chat.title}"
            )
    elif message.command[1] == "disable":
        cekset = await impo_off(message.chat.id)
        if not cekset:
            await message.reply("**Taklitçi modu zaten kapalı.**")
        else:
            await impo_off(message.chat.id)
            await message.reply(
                f"**Taklitçi modu başarıyla kapatıldı:** {message.chat.title}"
            )
    else:
        await message.reply(
            "**Taklitçi kullanıcı algılaması kullanımı: `/imposter enable|disable`**"
        )
