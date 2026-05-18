from functools import wraps
from typing import Callable, Awaitable, Any

from pyrogram import Client
from pyrogram.enums import ChatMemberStatus, ChatType
from pyrogram.types import Message

from config import BOT_USERNAME
from VIVAANXMUSIC.misc import SUDOERS, COMMANDERS


Handler = Callable[..., Awaitable[Any]]


# ────────────────────────────────────────────────────────────
# generic admin_required(priv1, priv2, …)
# ────────────────────────────────────────────────────────────
def admin_required(*privileges: str):
    """
    Usage:

    @app.on_message(filters.command("promote"))
    @admin_required("can_promote_members")
    async def handler(client, message): ...
    """

    def decorator(func: Handler) -> Handler:
        @wraps(func)
        async def wrapper(client: Client, message: Message, *a, **kw):
            if not message.from_user:  # anonymous admin?
                return await message.reply_text("Bu komutu kullanmak için hesabınızı gizlilikten çıkarın.")

            member = await message.chat.get_member(message.from_user.id)
            allowed = False
            if member.status == ChatMemberStatus.OWNER:
                allowed = True
            elif member.status == ChatMemberStatus.ADMINISTRATOR:
                if member.privileges:
                    allowed = all(
                        getattr(member.privileges, p, False) for p in privileges
                    )

            if not allowed:
                missing = ", ".join(privileges) or "admin"
                return await message.reply_text(f"`{missing}` izniniz yok.")
            return await func(client, message, *a, **kw)

        return wrapper

    return decorator


# ────────────────────────────────────────────────────────────
# Bot capability decorators
# ────────────────────────────────────────────────────────────
def _require_bot_priv(flag: str, friendly: str):
    def deco(func: Handler) -> Handler:
        @wraps(func)
        async def inner(client: Client, message: Message, *a, **kw):
            me = await client.get_chat_member(message.chat.id, BOT_USERNAME)
            if not (me.status == ChatMemberStatus.ADMINISTRATOR and getattr(me.privileges, flag)):
                return await message.reply_text(
                    f"**{message.chat.title}** içinde **{friendly}** yetkim yok."
                )
            return await func(client, message, *a, **kw)

        return inner

    return deco


bot_admin = _require_bot_priv("can_manage_chat", "sohbeti yönetme")
bot_can_ban = _require_bot_priv("can_restrict_members", "üyeleri kısıtlama")
bot_can_change_info = _require_bot_priv("can_change_info", "grup bilgisini değiştirme")
bot_can_promote = _require_bot_priv("can_promote_members", "üyeleri terfi ettirme")
bot_can_pin = _require_bot_priv("can_pin_messages", "mesaj sabitleme")
bot_can_del = _require_bot_priv("can_delete_messages", "mesaj silme")


# ────────────────────────────────────────────────────────────
# User‑side decorators
# ────────────────────────────────────────────────────────────
def _user_lacks_right(message: Message, text: str):
    return message.reply_text(text)


def user_admin(func: Handler) -> Handler:
    @wraps(func)
    async def wrapper(client: Client, message: Message, *a, **kw):
        if message.chat.type == ChatType.PRIVATE:
            return await message.reply("Bu komutu yalnızca gruplarda kullanın.")

        if message.sender_chat:  # anonymous channel admin
            if message.sender_chat.id == message.chat.id:
                return await message.reply("Anonim yönetici: lütfen kullanıcı hesabınıza geçin.")
            return await message.reply_text("Yönetici değilsiniz.")

        user_id = message.from_user.id
        member = await client.get_chat_member(message.chat.id, user_id)

        if (member.status not in COMMANDERS) and user_id not in SUDOERS.user_ids:
            return await message.reply_text("Yönetici değilsiniz.")
        return await func(client, message, *a, **kw)

    return wrapper


def _user_priv_required(flag: str, friendly: str):
    def deco(func: Handler) -> Handler:
        @wraps(func)
        async def inner(client: Client, message: Message, *a, **kw):
            user = await client.get_chat_member(message.chat.id, message.from_user.id)
            if (
                (user.status in COMMANDERS and not getattr(user.privileges, flag, False))
                and message.from_user.id not in SUDOERS.user_ids
            ):
                return await message.reply_text(f"{friendly} yetkiniz yok.")
            return await func(client, message, *a, **kw)

        return inner

    return deco


user_can_ban = _user_priv_required("can_restrict_members", "kullanıcıları kısıtlama")
user_can_del = _user_priv_required("can_delete_messages", "mesaj silme")
user_can_change_info = _user_priv_required("can_change_info", "grup bilgisini değiştirme")
user_can_promote = _user_priv_required("can_promote_members", "kullanıcı terfi ettirme")
