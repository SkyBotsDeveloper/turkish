
"""
-------------------------------------------------------------------------
Delete all group messages using an assistant account, with owner-only confirmation.

• /deleteall – prompts the owner for confirmation, then clears the chat history via assistant.
  Uses `assistant.delete_chat_history(chat_id, revoke=True)` under the hood.
  Falls back to manual batch deletion if needed.
-------------------------------------------------------------------------
"""

import asyncio

from pyrogram import filters
from pyrogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    CallbackQuery, Message, ChatInviteLink, ChatAdministratorRights
)
from pyrogram.enums import ChatMemberStatus
from pyrogram.errors import (
    UserNotParticipant, ChatAdminRequired, FloodWait,
    PeerIdInvalid, ChannelPrivate, MessageNotModified, MessageIdInvalid
)

from VIVAANXMUSIC import app
from VIVAANXMUSIC.logging import LOGGER as _LOGGER_FACTORY
from VIVAANXMUSIC.misc import SUDOERS
from VIVAANXMUSIC.utils.database import get_assistant
from VIVAANXMUSIC.utils.permissions import is_owner_or_sudoer, mention

log = _LOGGER_FACTORY(__name__)


def _confirm_kb(cmd: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("Evet", callback_data=f"{cmd}_yes"),
            InlineKeyboardButton("Hayır", callback_data=f"{cmd}_no"),
        ]
    ])


async def _safe_edit(cb: CallbackQuery, text: str):
    try:
        await cb.message.edit(text)
        return True
    except (ChannelPrivate, MessageNotModified, MessageIdInvalid, ChatAdminRequired) as e:
        log.warning("Safe edit suppressed error: %s", e)
        try:
            await cb.answer(text[:200] if len(text) > 200 else text, show_alert=False)
        except Exception:
            pass
        return False
    except Exception as e:
        log.error("Unexpected edit error: %s", e)
        try:
            await cb.answer("İşlem tamamlandı.", show_alert=False)
        except Exception:
            pass
        return False


@app.on_message(filters.command("deleteall") & filters.group)
async def deleteall_command(client, message: Message):
    ok, owner = await is_owner_or_sudoer(client, message.chat.id, message.from_user.id)
    if not ok:
        owner_mention = mention(owner.id, owner.first_name) if owner else "grup sahibi"
        return await message.reply_text(
            f"Üzgünüm {message.from_user.mention}, /deleteall komutunu yalnızca {owner_mention} kullanabilir."
        )

    bot_member = await client.get_chat_member(message.chat.id, client.me.id)
    priv = bot_member.privileges
    if not (priv.can_delete_messages and priv.can_invite_users and priv.can_promote_members):
        return await message.reply_text(
            "delete_messages, invite_users ve promote_members yetkilerine sahip yönetici olmam gerekiyor."
        )

    await message.reply(
        f"{message.from_user.mention}, tüm mesajların silinmesini onaylıyor musunuz?",
        reply_markup=_confirm_kb("deleteall")
    )


@app.on_callback_query(filters.regex(r"^deleteall_(yes|no)$"))
async def deleteall_callback(client, callback: CallbackQuery):
    _, ans = callback.data.split("_")
    chat_id = callback.message.chat.id
    uid = callback.from_user.id

    ok, _ = await is_owner_or_sudoer(client, chat_id, uid)
    if not ok:
        return await callback.answer("Yalnızca grup sahibi onaylayabilir.", show_alert=True)

    if ans == "no":
        await _safe_edit(callback, "Tümünü silme iptal edildi.")
        return

    await _safe_edit(callback, "⏳ Tüm mesajlar siliniyor...")

    assistant = await get_assistant(chat_id)
    ass_me = await assistant.get_me()
    ass_id = ass_me.id

    try:
        member = await client.get_chat_member(chat_id, ass_id)
        if member.status in (ChatMemberStatus.BANNED, ChatMemberStatus.LEFT):
            raise UserNotParticipant
    except (UserNotParticipant, PeerIdInvalid):
        try:
            link: ChatInviteLink = await client.create_chat_invite_link(chat_id, member_limit=1)
            await assistant.join_chat(link.invite_link)
            await asyncio.sleep(1)
        except ChatAdminRequired:
            await _safe_edit(callback, "Yardımcı davet edilemedi: davet yetkisi eksik.")
            return
        except Exception as e:
            log.error("Invite assistant error: %s", e)
            await _safe_edit(callback, f"Yardımcı eklenemedi: {e}")
            return

    try:
        await client.promote_chat_member(
            chat_id, ass_id,
            privileges=ChatAdministratorRights(can_delete_messages=True)
        )
    except ChatAdminRequired:
        await _safe_edit(callback, "Yardımcı terfi ettirilemedi: terfi yetkisi eksik.")
        return
    except Exception as e:
        log.error("Promote assistant error: %s", e)
        await _safe_edit(callback, f"Yardımcı terfi ettirilemedi: {e}")
        return

    try:
        deleted_count: int = await assistant.delete_chat_history(chat_id, revoke=True)
        await _safe_edit(callback, f"✅ {deleted_count} mesaj başarıyla silindi.")
        try:
            await client.promote_chat_member(chat_id, ass_id, privileges=ChatAdministratorRights())
        except Exception as e:
            log.warning("Assistant demote skipped: %s", e)
        try:
            await assistant.leave_chat(chat_id)
        except Exception:
            pass
        return
    except ChatAdminRequired:
        await _safe_edit(callback, "⚠️ API ile tüm geçmiş temizlenemiyor (yönetici yetkisi eksik). Toplu silmeye geçiliyor...")
    except Exception as e:
        log.error("delete_chat_history failed: %s", e)

    await _fallback_batch_delete(client, assistant, callback)


async def _fallback_batch_delete(client, assistant, callback: CallbackQuery):
    chat_id = callback.message.chat.id
    await _safe_edit(callback, "Yedek yöntem: mesajlar toplu siliniyor...")
    batch, count = [], 0

    async for msg in assistant.get_chat_history(chat_id):
        if msg.id == callback.message.id:
            continue
        batch.append(msg.id)
        if len(batch) >= 100:
            try:
                await assistant.delete_messages(chat_id, batch)
                count += len(batch)
            except FloodWait as e:
                await asyncio.sleep(e.value)
            except Exception as e:
                log.error("Batch delete error: %s", e)
            batch.clear()

    if batch:
        try:
            await assistant.delete_messages(chat_id, batch)
            count += len(batch)
        except Exception as e:
            log.error("Final batch delete error: %s", e)

    try:
        await _safe_edit(callback, f"✅ Yedek yöntemle yaklaşık {count} mesaj silindi.")
    finally:
        ass_id = (await assistant.get_me()).id
        try:
            try:
                await client.promote_chat_member(chat_id, ass_id, privileges=ChatAdministratorRights())
            except Exception as e:
                log.warning("Assistant demote skipped: %s", e)
            await assistant.leave_chat(chat_id)
        except Exception:
            pass
