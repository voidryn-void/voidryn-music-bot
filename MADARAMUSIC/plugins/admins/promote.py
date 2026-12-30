# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from functools import wraps

from pyrogram import filters, enums
from pyrogram.types import ChatPrivileges
from pyrogram.errors import ChatAdminRequired

from MADARAMUSIC import app


def mention(user_id, name):
    return f"[{name}](tg://user?id={user_id})"


def admin_required(*privileges):
    def decorator(func):
        @wraps(func)
        async def wrapper(client, message):

            if not message.from_user:
                return await message.reply_text(
                    "❌ Anonymous admins cannot use this command."
                )

            try:
                member = await client.get_chat_member(
                    message.chat.id,
                    message.from_user.id,
                )

                if member.status == enums.ChatMemberStatus.OWNER:
                    return await func(client, message)

                if member.status != enums.ChatMemberStatus.ADMINISTRATOR:
                    return await message.reply_text(
                        "❌ You are not an admin."
                    )

                if not member.privileges:
                    return await message.reply_text(
                        "❌ Cannot retrieve your admin permissions."
                    )

                missing = [
                    privilege
                    for privilege in privileges
                    if not getattr(member.privileges, privilege, False)
                ]

                if missing:
                    return await message.reply_text(
                        "❌ Missing permissions: "
                        + ", ".join(missing)
                    )

                return await func(client, message)

            except Exception:
                return await message.reply_text(
                    "❌ Unable to verify your admin permissions."
                )

        return wrapper
    return decorator


async def extract_user_and_title(message, client):
    if not message.text:
        return None, None, None

    parts = message.text.split(maxsplit=1)
    text = parts[1].strip() if len(parts) > 1 else ""

    if message.reply_to_message:
        user = message.reply_to_message.from_user

        if not user:
            await message.reply_text(
                "❌ Cannot identify the replied user."
            )
            return None, None, None

        return user.id, user.first_name, text or None

    args = text.split(maxsplit=1)

    if not args:
        await message.reply_text(
            "Please specify a username or user ID."
        )
        return None, None, None

    try:
        user = await client.get_users(args[0])
        title = args[1] if len(args) > 1 else None

        return user.id, user.first_name, title

    except Exception:
        await message.reply_text(
            "❌ User not found."
        )
        return None, None, None


def format_promotion_message(
    chat_name,
    user_mention,
    admin_mention,
    action,
):
    if action == "promote":
        heading = "👑 <b>USER PROMOTED</b>"
    else:
        heading = "🚫 <b>USER DEMOTED</b>"

    return (
        f"{heading}\n\n"
        f"💎 <b>Chat:</b> {chat_name}\n"
        f"🔥 <b>User:</b> {user_mention}\n"
        f"👑 <b>Admin:</b> {admin_mention}"
    )


async def promote_user(
    client,
    message,
    full=False,
):
    user_id, first_name, title = await extract_user_and_title(
        message,
        client,
    )

    if not user_id:
        return

    try:
        member = await client.get_chat_member(
            message.chat.id,
            user_id,
        )

        if member.status in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ):
            return await message.reply_text(
                "⚠️ This user is already an admin."
            )

        if full:
            privileges = ChatPrivileges(
                can_manage_chat=True,
                can_change_info=True,
                can_delete_messages=True,
                can_invite_users=True,
                can_restrict_members=True,
                can_pin_messages=True,
                can_promote_members=True,
                can_manage_video_chats=True,
                is_anonymous=False,
            )
        else:
            privileges = ChatPrivileges(
                can_manage_chat=True,
                can_change_info=False,
                can_delete_messages=True,
                can_invite_users=True,
                can_restrict_members=False,
                can_pin_messages=True,
                can_promote_members=False,
                can_manage_video_chats=True,
                is_anonymous=False,
            )

        await client.promote_chat_member(
            chat_id=message.chat.id,
            user_id=user_id,
            privileges=privileges,
        )

        if title:
            try:
                await client.set_administrator_title(
                    message.chat.id,
                    user_id,
                    title,
                )
            except Exception:
                pass

        user_tag = mention(user_id, first_name)
        admin_tag = mention(
            message.from_user.id,
            message.from_user.first_name,
        )

        result = format_promotion_message(
            message.chat.title,
            user_tag,
            admin_tag,
            "promote",
        )

        await message.reply_text(result)

    except ChatAdminRequired:
        await message.reply_text(
            "❌ Bot needs admin permission to promote members."
        )

    except Exception:
        await message.reply_text(
            "❌ Promotion failed. Check bot permissions."
        )


@app.on_message(
    filters.command("promote") & filters.group
)
@admin_required("can_promote_members")
async def promote_command_handler(client, message):
    await promote_user(client, message, full=False)


@app.on_message(
    filters.command("fullpromote") & filters.group
)
@admin_required("can_promote_members")
async def fullpromote_command_handler(client, message):
    await promote_user(client, message, full=True)


@app.on_message(
    filters.command("demote") & filters.group
)
@admin_required("can_promote_members")
async def demote_command_handler(client, message):

    user_id, first_name, _ = await extract_user_and_title(
        message,
        client,
    )

    if not user_id:
        return

    try:
        member = await client.get_chat_member(
            message.chat.id,
            user_id,
        )

        if member.status != enums.ChatMemberStatus.ADMINISTRATOR:
            return await message.reply_text(
                "⚠️ This user is not an admin."
            )

        await client.promote_chat_member(
            chat_id=message.chat.id,
            user_id=user_id,
            privileges=ChatPrivileges(),
        )

        user_tag = mention(user_id, first_name)
        admin_tag = mention(
            message.from_user.id,
            message.from_user.first_name,
        )

        result = format_promotion_message(
            message.chat.title,
            user_tag,
            admin_tag,
            "demote",
        )

        await message.reply_text(result)

    except ChatAdminRequired:
        await message.reply_text(
            "❌ Bot needs promote permissions."
        )

    except Exception:
        await message.reply_text(
            "❌ Demotion failed. Check bot permissions."
        )
