"""
-------------------------------------------------------------------------
Single-user moderation commands with complete edge-case handling.

• /ban     – ban a user
• /unban   – unban a user
• /mute    – mute a user
• /unmute  – unmute a user
• /tmute   – temporary mute (e.g., /tmute @user 1h)
• /kick    – kick a user (auto-unban after 2s)
• /dban    – delete message & ban (reply only)
• /sban    – silent ban (no notification)
• /kickme  – user self-kick (auto-unban after 3s)
• /tban    – temporary ban (e.g., /tban @user 1d)

All commands accept reply, @username, or user-ID.
Usage hints, duplicate-state checks, and safe RPC handling throughout.
-------------------------------------------------------------------------
"""

import asyncio
import datetime as dt
from typing import Optional

from pyrogram import filters, enums
from pyrogram.errors import ChatAdminRequired, UserAdminInvalid, UserNotParticipant, RPCError
from pyrogram.types import Message, ChatPermissions

from VIVAANXMUSIC import app
from VIVAANXMUSIC.utils.decorator import admin_required
from VIVAANXMUSIC.utils.permissions import extract_user_and_reason, mention, parse_time

# ────────────────────────────────────────────────────────────
# Constants & Helpers
# ────────────────────────────────────────────────────────────
_DEF_MUTE_PERMS = ChatPermissions()

_USAGES = {
    "ban":    "/ban @kullanıcı [sebep] — veya /ban [sebep] ile yanıt verin",
    "unban":  "/unban @kullanıcı [sebep] — veya /unban [sebep] ile yanıt verin",
    "mute":   "/mute @kullanıcı [sebep] — veya /mute [sebep] ile yanıt verin",
    "unmute": "/unmute @kullanıcı [sebep] — veya /unmute [sebep] ile yanıt verin",
    "tmute":  "/tmute @kullanıcı <süre> [sebep] — veya /tmute <süre> [sebep] ile yanıt verin",
    "kick":   "/kick @kullanıcı [sebep] — veya /kick [sebep] ile yanıt verin",
    "dban":   "Bir kullanıcının mesajına /dban [sebep] ile yanıt verin",
    "sban":   "/sban @kullanıcı — veya /sban ile yanıt verin",
    "tban":   "/tban @kullanıcı <süre> [sebep] — veya /tban <süre> [sebep] ile yanıt verin",
    "kickme": "/kickme — kendinizi gruptan attırın",
}

def _usage(cmd: str) -> str:
    return _USAGES.get(cmd, "Geçersiz kullanım.")


_ACTION_NAMES = {
    "Ban": "Yasaklama",
    "Unban": "Yasak kaldırma",
    "Mute": "Susturma",
    "Unmute": "Susturma kaldırma",
    "Kick": "Atma",
}

def _format_success(action: str, msg: Message, uid: int, name: str, reason: Optional[str]) -> str:
    chat = msg.chat.title
    user_m  = mention(uid, name)
    admin_m = mention(msg.from_user.id, msg.from_user.first_name)
    action_text = _ACTION_NAMES.get(action, action)
    text = (
        f"» {chat} içinde kullanıcı işlemi: {action_text}\n"
        f" Kullanıcı : {user_m}\n"
        f" Yönetici : {admin_m}"
    )
    if reason:
        text += f"\nSebep: {reason}"
    return text

async def _get_member_safe(client, chat_id: int, user_id: int):
    try:
        return await client.get_chat_member(chat_id, user_id)
    except (UserNotParticipant, RPCError):
        return None

async def _get_bot_member(client, chat_id: int):
    me = await client.get_me()
    return await _get_member_safe(client, chat_id, me.id)

def _is_admin_status(status: enums.ChatMemberStatus) -> bool:
    return status in (enums.ChatMemberStatus.ADMINISTRATOR, enums.ChatMemberStatus.OWNER)

# ────────────────────────────────────────────────────────────
# /ban
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("ban"))
@admin_required("can_restrict_members")
async def ban_cmd(client, message: Message):
    if len(message.command) == 1 and not message.reply_to_message:
        return await message.reply_text(_usage("ban"))

    uid, name, reason = await extract_user_and_reason(message, client)
    if not uid:
        return

    target = await _get_member_safe(client, message.chat.id, uid)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini yasaklayamam.")

    if target and target.status == enums.ChatMemberStatus.BANNED:
        return await message.reply_text("Kullanıcı zaten yasaklı.")

    try:
        await client.ban_chat_member(message.chat.id, uid)
        await message.reply_text(_format_success("Ban", message, uid, name, reason))
    except ChatAdminRequired:
        await message.reply_text("Yasaklama yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi yasaklayamam.")

# ────────────────────────────────────────────────────────────
# /unban
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("unban"))
@admin_required("can_restrict_members")
async def unban_cmd(client, message: Message):
    if len(message.command) == 1 and not message.reply_to_message:
        return await message.reply_text(_usage("unban"))

    uid, name, reason = await extract_user_and_reason(message, client)
    if not uid:
        return
    mem = await _get_member_safe(client, message.chat.id, uid)
    if not mem or mem.status != enums.ChatMemberStatus.BANNED:
        return await message.reply_text("Kullanıcı yasaklı değil.")

    try:
        await client.unban_chat_member(message.chat.id, uid)
        await message.reply_text(_format_success("Unban", message, uid, name, reason))
    except ChatAdminRequired:
        await message.reply_text("Yasak kaldırma yetkisine ihtiyacım var.")

# ────────────────────────────────────────────────────────────
# /mute
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("mute"))
@admin_required("can_restrict_members")
async def mute_cmd(client, message: Message):
    if len(message.command) == 1 and not message.reply_to_message:
        return await message.reply_text(_usage("mute"))

    uid, name, reason = await extract_user_and_reason(message, client)
    if not uid:
        return

    target = await _get_member_safe(client, message.chat.id, uid)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini susturamam.")

    if target and target.status == enums.ChatMemberStatus.RESTRICTED and target.permissions == _DEF_MUTE_PERMS:
        return await message.reply_text("Kullanıcı zaten susturulmuş.")

    try:
        await client.restrict_chat_member(message.chat.id, uid, _DEF_MUTE_PERMS)
        await message.reply_text(_format_success("Mute", message, uid, name, reason))
    except ChatAdminRequired:
        await message.reply_text("Susturma yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi susturamam.")

# ────────────────────────────────────────────────────────────
# /unmute
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("unmute"))
@admin_required("can_restrict_members")
async def unmute_cmd(client, message: Message):
    if len(message.command) == 1 and not message.reply_to_message:
        return await message.reply_text(_usage("unmute"))

    uid, name, reason = await extract_user_and_reason(message, client)
    if not uid:
        return
    mem = await _get_member_safe(client, message.chat.id, uid)
    if not mem or mem.status != enums.ChatMemberStatus.RESTRICTED:
        return await message.reply_text("Kullanıcı susturulmuş değil.")

    perms = ChatPermissions(
        can_send_messages=True,
        can_send_media_messages=True,
        can_send_polls=True,
        can_send_other_messages=True,
        can_add_web_page_previews=True,
        can_invite_users=True,
    )
    try:
        await client.restrict_chat_member(message.chat.id, uid, perms)
        await message.reply_text(_format_success("Unmute", message, uid, name, reason))
    except ChatAdminRequired:
        await message.reply_text("Susturmayı kaldırma yetkisine ihtiyacım var.")

# ────────────────────────────────────────────────────────────
# /tmute
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("tmute"))
@admin_required("can_restrict_members")
async def tmute_cmd(client, message: Message):
    if ((not message.reply_to_message and len(message.command) < 3) or
        (message.reply_to_message and len(message.command) < 2)):
        return await message.reply_text(_usage("tmute"))

    if message.reply_to_message:
        user    = message.reply_to_message.from_user
        time_arg= message.command[1]
        reason  = message.text.partition(time_arg)[2].strip()
    else:
        user = await client.get_users(message.command[1])
        if not user:
            return await message.reply_text("Bu kullanıcıyı bulamıyorum.")
        time_arg= message.command[2]
        reason  = message.text.partition(time_arg)[2].strip()

    target = await _get_member_safe(client, message.chat.id, user.id)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini susturamam.")

    delta = parse_time(time_arg)
    if not delta:
        return await message.reply_text("Geçersiz süre biçimi. s/m/h/d son eklerini kullanın.")

    until = dt.datetime.now(dt.timezone.utc) + delta
    try:
        await client.restrict_chat_member(message.chat.id, user.id, _DEF_MUTE_PERMS, until_date=until)
        await message.reply_text(_format_success(f"{time_arg} süreyle susturma", message, user.id, user.first_name, reason))
    except ChatAdminRequired:
        await message.reply_text("Susturma yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi susturamam.")

# ────────────────────────────────────────────────────────────
# /kick
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("kick"))
@admin_required("can_restrict_members")
async def kick_cmd(client, message: Message):
    if len(message.command) == 1 and not message.reply_to_message:
        return await message.reply_text(_usage("kick"))

    uid, name, reason = await extract_user_and_reason(message, client)
    if not uid:
        return

    target = await _get_member_safe(client, message.chat.id, uid)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini atamam.")

    try:
        await client.ban_chat_member(message.chat.id, uid)
        await asyncio.sleep(2)
        await client.unban_chat_member(message.chat.id, uid)
        await message.reply_text(_format_success("Kick", message, uid, name, reason))
    except ChatAdminRequired:
        await message.reply_text("Yasaklama yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi atamam.")

# ────────────────────────────────────────────────────────────
# /dban
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("dban"))
@admin_required("can_restrict_members", "can_delete_messages")
async def dban_cmd(client, message: Message):
    if not message.reply_to_message:
        return await message.reply_text(_usage("dban"))

    user   = message.reply_to_message.from_user
    reason = message.text.split(None, 1)[1] if len(message.command) > 1 else None

    target = await _get_member_safe(client, message.chat.id, user.id)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini yasaklayamam.")

    try:
        await client.ban_chat_member(message.chat.id, user.id)
        await message.reply_to_message.delete()
        await message.reply_text(_format_success("Ban", message, user.id, user.first_name, reason))
    except ChatAdminRequired:
        await message.reply_text("Yasaklama ve mesaj silme yetkilerine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi yasaklayamam.")

# ────────────────────────────────────────────────────────────
# /sban
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("sban"))
@admin_required("can_restrict_members")
async def sban_cmd(client, message: Message):
    if len(message.command) == 1 and not message.reply_to_message:
        return await message.reply_text(_usage("sban"))

    uid, _, _ = await extract_user_and_reason(message, client)
    if not uid:
        return

    target = await _get_member_safe(client, message.chat.id, uid)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini yasaklayamam.")

    try:
        await client.ban_chat_member(message.chat.id, uid)
        await message.delete()  # silent
    except ChatAdminRequired:
        await message.reply_text("Yasaklama yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi yasaklayamam.")

# ────────────────────────────────────────────────────────────
# /kickme
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("kickme"))
async def kickme_cmd(client, message: Message):
    if message.chat.type == enums.ChatType.PRIVATE:
        return

    target = await _get_member_safe(client, message.chat.id, message.from_user.id)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Güzel deneme, patron 😅 yöneticileri veya sahibini atamam.")

    bot_mem = await _get_bot_member(client, message.chat.id)
    if not bot_mem or not getattr(bot_mem, "can_restrict_members", False):
        return await message.reply_text("Sizi atmak için yasaklama yetkisine ihtiyacım var. Bir yöneticiden bu yetkiyi vermesini isteyin.")

    try:
        await client.ban_chat_member(message.chat.id, message.from_user.id)
        await asyncio.sleep(3)
        await client.unban_chat_member(message.chat.id, message.from_user.id)
        await message.reply_text("Gruptan atıldınız. 👟💥")
    except ChatAdminRequired:
        await message.reply_text("Yasaklama yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Yöneticileri veya grup sahibini atamam.")

# ────────────────────────────────────────────────────────────
# /tban
# ────────────────────────────────────────────────────────────
@app.on_message(filters.command("tban"))
@admin_required("can_restrict_members")
async def tban_cmd(client, message: Message):
    if ((not message.reply_to_message and len(message.command) < 3) or
        (message.reply_to_message and len(message.command) < 2)):
        return await message.reply_text(_usage("tban"))

    if message.reply_to_message:
        user    = message.reply_to_message.from_user
        time_arg= message.command[1]
        reason  = message.text.partition(time_arg)[2].strip()
    else:
        user = await client.get_users(message.command[1])
        if not user:
            return await message.reply_text("Bu kullanıcıyı bulamıyorum.")
        time_arg= message.command[2]
        reason  = message.text.partition(time_arg)[2].strip()

    target = await _get_member_safe(client, message.chat.id, user.id)
    if target and _is_admin_status(target.status):
        return await message.reply_text("Bir yöneticiyi veya grup sahibini yasaklayamam.")

    delta = parse_time(time_arg)
    if not delta:
        return await message.reply_text("Geçersiz süre biçimi. s/m/h/d son eklerini kullanın.")

    until = dt.datetime.now(dt.timezone.utc) + delta
    try:
        await client.ban_chat_member(message.chat.id, user.id, until_date=until)
        await message.reply_text(_format_success(f"{time_arg} süreyle yasaklama", message, user.id, user.first_name, reason))
    except ChatAdminRequired:
        await message.reply_text("Yasaklama yetkisine ihtiyacım var.")
    except UserAdminInvalid:
        await message.reply_text("Bir yöneticiyi yasaklayamam.")
