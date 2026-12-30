# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import datetime

from pyrogram import enums, filters
from pyrogram.types import ChatPermissions
from pyrogram.errors.exceptions.bad_request_400 import (
    ChatAdminRequired,
    UserAdminInvalid,
)

from MADARAMUSIC import app


# KripanshEmojis_by_fStikBot pack IDs are retained as reference values.
_KE_BAN = 6129906126625447892
_KE_UNBAN = 6129812419028982717
_KE_MUTE = 6129805465476929485
_KE_SKULL = 6132184924603554220
_KE_WARN = 6129782440157256336
_KE_ANGEL = 6129518870899203008
_KE_CROWN = 6129705083501293112
_KE_BLOCK = 6129840374971112593
_KE_FIRE = 6129792056589031358
_KE_OK = 6129705667616841573
_KE_ANGRY = 6129530544620314433


def ke(eid, fallback):
    # Use Unicode fallback; custom emoji IDs are not rendered by this helper.
    return fallback


def mention(user_id, name, use_mention=True):
    if use_mention:
        return f"[{name}](tg://openmessage?user_id={user_id})"
    return f"[{name}](https://t.me/{user_id})"


async def get_userid_from_username(username):
    try:
        user = await app.get_users(username)
        return [user.id, user.first_name]
    except Exception:
        return None


async def ban_user(
    user_id, first_name, admin_id, admin_name, chat_id, reason, time=None
):
    try:
        await app.ban_chat_member(chat_id, user_id)
    except ChatAdminRequired:
        return "Make sure that you have given me that right", False
    except UserAdminInvalid:
        return "I won't ban an admin bruh!!", False
    except Exception as e:
        return f"Oops!!\n{e}", False

    user_link = mention(user_id, first_name)
    admin_link = mention(admin_id, admin_name)
    text = (
        f"{ke(_KE_SKULL, '💀')} {ke(_KE_BAN, '🔒')} <b>ᴜsᴇʀ ʙᴀɴɴᴇᴅ</b>\n\n"
        f"{ke(_KE_BLOCK, '🚫')} <b>ᴜsᴇʀ :</b> {user_link}\n"
        f"{ke(_KE_CROWN, '👑')} <b>ᴀᴅᴍɪɴ :</b> {admin_link}\n"
    )
    if reason:
        text += f"{ke(_KE_WARN, '⚠️')} <b>ʀᴇᴀsᴏɴ :</b> <code>{reason}</code>\n"
    if time:
        text += f"{ke(_KE_FIRE, '🔥')} <b>ᴛɪᴍᴇ :</b> <code>{time}</code>\n"
    return text, True


async def unban_user(user_id, first_name, admin_id, admin_name, chat_id):
    try:
        await app.unban_chat_member(chat_id, user_id)
    except ChatAdminRequired:
        return f"{ke(_KE_WARN, '⚠️')} Make sure that you have given me that right"
    except Exception as e:
        return f"{ke(_KE_ANGRY, '🤬')} Oops!!\n{e}"

    return (
        f"{ke(_KE_UNBAN, '✅')} {ke(_KE_ANGEL, '👼')} <b>ᴜsᴇʀ ᴜɴʙᴀɴɴᴇᴅ</b>\n\n"
        f"{ke(_KE_OK, '👍')} <b>ᴜsᴇʀ :</b> {mention(user_id, first_name)}\n"
        f"{ke(_KE_CROWN, '👑')} <b>ᴀᴅᴍɪɴ :</b> {mention(admin_id, admin_name)}"
    )


async def mute_user(
    user_id, first_name, admin_id, admin_name, chat_id, reason, time=None
):
    try:
        if time:
            until = datetime.datetime.now(datetime.timezone.utc) + time
            await app.restrict_chat_member(
                chat_id, user_id, ChatPermissions(), until_date=until
            )
        else:
            await app.restrict_chat_member(chat_id, user_id, ChatPermissions())
    except ChatAdminRequired:
        return "Make sure that you have given me that right", False
    except UserAdminInvalid:
        return "I won't mute an admin bruh!!", False
    except Exception as e:
        return f"Oops!!\n{e}", False

    text = (
        f"{ke(_KE_MUTE, '⚡')} {ke(_KE_BAN, '🔒')} <b>ᴜsᴇʀ ᴍᴜᴛᴇᴅ</b>\n\n"
        f"{ke(_KE_BLOCK, '🚫')} <b>ᴜsᴇʀ :</b> {mention(user_id, first_name)}\n"
        f"{ke(_KE_CROWN, '👑')} <b>ᴀᴅᴍɪɴ :</b> {mention(admin_id, admin_name)}\n"
    )
    if reason:
        text += f"{ke(_KE_WARN, '⚠️')} <b>ʀᴇᴀsᴏɴ :</b> <code>{reason}</code>\n"
    if time:
        text += f"{ke(_KE_FIRE, '🔥')} <b>ᴛɪᴍᴇ :</b> <code>{time}</code>\n"
    return text, True


async def unmute_user(user_id, first_name, admin_id, admin_name, chat_id):
    try:
        await app.restrict_chat_member(
            chat_id,
            user_id,
            ChatPermissions(
                can_send_messages=True,
                can_send_media_messages=True,
                can_send_other_messages=True,
                can_send_polls=True,
                can_add_web_page_previews=True,
                can_invite_users=True,
            ),
        )
    except ChatAdminRequired:
        return f"{ke(_KE_WARN, '⚠️')} Make sure that you have given me that right"
    except Exception as e:
        return f"{ke(_KE_ANGRY, '🤬')} Oops!!\n{e}"

    return (
        f"{ke(_KE_UNBAN, '✅')} {ke(_KE_ANGEL, '👼')} <b>ᴜsᴇʀ ᴜɴᴍᴜᴛᴇᴅ</b>\n\n"
        f"{ke(_KE_OK, '👍')} <b>ᴜsᴇʀ :</b> {mention(user_id, first_name)}\n"
        f"{ke(_KE_CROWN, '👑')} <b>ᴀᴅᴍɪɴ :</b> {mention(admin_id, admin_name)}"
    )


async def get_target(message, argument_index=1):
    if message.reply_to_message and message.reply_to_message.from_user:
        user = message.reply_to_message.from_user
        return user.id, user.first_name

    if len(message.command) <= argument_index:
        return None

    value = message.command[argument_index]
    try:
        return int(value), "User"
    except ValueError:
        return await get_userid_from_username(value)


async def has_restrict_permission(message):
    if not message.from_user:
        return False
    try:
        member = await message.chat.get_member(message.from_user.id)
        if member.status == enums.ChatMemberStatus.OWNER:
            return True
        return (
            member.status == enums.ChatMemberStatus.ADMINISTRATOR
            and bool(member.privileges)
            and member.privileges.can_restrict_members
        )
    except Exception:
        return False


async def permission_denied(message, action):
    await message.reply_text(
        f"{ke(_KE_BLOCK, '🚫')} <b>ʏᴏᴜ ᴅᴏɴ'ᴛ ʜᴀᴠᴇ ᴘᴇʀᴍɪssɪᴏɴ ᴛᴏ {action} sᴏᴍᴇᴏɴᴇ</b>"
    )


@app.on_message(filters.command("ban") & filters.group)
async def ban_command_handler(client, message):
    if not await has_restrict_permission(message):
        return await permission_denied(message, "ban")

    target = await get_target(message)
    if not target:
        return await message.reply_text(
            "Please specify a valid user or reply to that user's message"
        )

    user_id, first_name = target
    reason = None
    if message.reply_to_message:
        reason = message.text.split(None, 1)[1] if len(message.command) > 1 else None
    elif len(message.command) > 2:
        reason = " ".join(message.command[2:])

    text, success = await ban_user(
        user_id, first_name, message.from_user.id,
        message.from_user.first_name, message.chat.id, reason
    )
    await message.reply_text(text)


@app.on_message(filters.command("unban") & filters.group)
async def unban_command_handler(client, message):
    if not await has_restrict_permission(message):
        return await permission_denied(message, "unban")

    target = await get_target(message)
    if not target:
        return await message.reply_text(
            "Please specify a valid user or reply to that user's message"
        )

    user_id, first_name = target
    text = await unban_user(
        user_id, first_name, message.from_user.id,
        message.from_user.first_name, message.chat.id
    )
    await message.reply_text(text)


@app.on_message(filters.command("mute") & filters.group)
async def mute_command_handler(client, message):
    if not await has_restrict_permission(message):
        return await permission_denied(message, "mute")

    target = await get_target(message)
    if not target:
        return await message.reply_text(
            "Please specify a valid user or reply to that user's message"
        )

    user_id, first_name = target
    reason = None
    if message.reply_to_message:
        reason = message.text.split(None, 1)[1] if len(message.command) > 1 else None
    elif len(message.command) > 2:
        reason = " ".join(message.command[2:])

    text, success = await mute_user(
        user_id, first_name, message.from_user.id,
        message.from_user.first_name, message.chat.id, reason
    )
    await message.reply_text(text)


@app.on_message(filters.command("unmute") & filters.group)
async def unmute_command_handler(client, message):
    if not await has_restrict_permission(message):
        return await permission_denied(message, "unmute")

    target = await get_target(message)
    if not target:
        return await message.reply_text(
            "Please specify a valid user or reply to that user's message"
        )

    user_id, first_name = target
    text = await unmute_user(
        user_id, first_name, message.from_user.id,
        message.from_user.first_name, message.chat.id
    )
    await message.reply_text(text)


def parse_duration(value):
    if len(value) < 2 or not value[:-1].isdigit():
        return None
    amount = int(value[:-1])
    if amount <= 0:
        return None
    unit = value[-1].lower()
    if unit == "m":
        return datetime.timedelta(minutes=amount)
    if unit == "h":
        return datetime.timedelta(hours=amount)
    if unit == "d":
        return datetime.timedelta(days=amount)
    return None


@app.on_message(filters.command("tmute") & filters.group)
async def tmute_command_handler(client, message):
    if not await has_restrict_permission(message):
        return await permission_denied(message, "mute")

    if message.reply_to_message and message.reply_to_message.from_user:
        target = (
            message.reply_to_message.from_user.id,
            message.reply_to_message.from_user.first_name,
        )
        duration_arg = message.command[1] if len(message.command) > 1 else None
    else:
        target = await get_target(message)
        duration_arg = message.command[2] if len(message.command) > 2 else None

    if not target or not duration_arg:
        return await message.reply_text(
            "Please specify a user and duration.\nFormat: `/tmute @username 2m` or reply with `/tmute 2m`"
        )

    duration = parse_duration(duration_arg)
    if not duration:
        return await message.reply_text(
            "Wrong format! Use a positive duration such as 2m, 3h, or 1d."
        )

    user_id, first_name = target
    text, success = await mute_user(
        user_id, first_name, message.from_user.id,
        message.from_user.first_name, message.chat.id,
        reason=None, time=duration
    )
    await message.reply_text(text)
