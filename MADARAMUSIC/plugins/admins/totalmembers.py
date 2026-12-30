# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import csv
import io

from pyrogram import filters
from pyrogram.enums import ChatMemberStatus

from MADARAMUSIC import app
from MADARAMUSIC.utils.Madara_ban import admin_filter


# -----------------------------------------------
# ADMIN CHECK
# -----------------------------------------------

async def check_admin(client, message):

    if not message.from_user:
        return False

    try:
        member = await client.get_chat_member(
            message.chat.id,
            message.from_user.id,
        )

        return member.status in (
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.OWNER,
        )

    except Exception:
        return False


# -----------------------------------------------
# EXPORT GROUP MEMBERS
# -----------------------------------------------

@app.on_message(
    filters.command("user")
    & admin_filter
)
async def user_command(client, message):

    if message.chat.type.value == "private":
        return await message.reply_text(
            "⚠️ This command is only available in groups."
        )

    status = await check_admin(client, message)

    if not status:
        return await message.reply_text(
            "🚫 Only group admins can use this command."
        )

    status_msg = await message.reply_text(
        "⏳ Preparing the member list..."
    )

    output = io.StringIO()

    writer = csv.DictWriter(
        output,
        fieldnames=["username", "userid"],
    )

    writer.writeheader()

    total_members = 0

    try:

        async for member in client.get_chat_members(
            message.chat.id
        ):

            user = member.user

            if user.is_deleted:
                continue

            writer.writerow({
                "username": user.username or "",
                "userid": user.id,
            })

            total_members += 1

        if total_members == 0:
            return await status_msg.edit_text(
                "⚠️ No members found."
            )

        document = io.BytesIO(
            output.getvalue().encode("utf-8")
        )

        document.name = (
            f"VOIDRYN_members_{message.chat.id}.csv"
        )

        await client.send_document(
            chat_id=message.chat.id,
            document=document,
            caption=(
                "📋 **VOIDRYN MUSIC - MEMBER LIST**\n\n"
                f"👥 Total members exported: `{total_members}`"
            ),
            reply_to_message_id=message.id,
        )

        await status_msg.delete()

    except Exception as error:

        await status_msg.edit_text(
            f"❌ Unable to export members: {error}"
        )

    finally:
        output.close()


# -----------------------------------------------
# GENERATE GROUP INVITE LINK
# -----------------------------------------------

@app.on_message(
    filters.command("givelink")
)
async def give_link_command(client, message):

    if message.chat.type.value == "private":
        return await message.reply_text(
            "⚠️ Use this command inside a group."
        )

    if not await check_admin(client, message):
        return await message.reply_text(
            "🚫 Only group admins can generate invite links."
        )

    try:

        link = await client.export_chat_invite_link(
            message.chat.id
        )

        await message.reply_text(
            "🔗 **VOIDRYN MUSIC - GROUP INVITE LINK**\n\n"
            f"{link}"
        )

    except Exception:
        await message.reply_text(
            "❌ Unable to generate the invite link. "
            "Check the bot's invite-link permissions."
        )


# -----------------------------------------------
# END OF VOIDRYN TOTAL MEMBERS
# -----------------------------------------------
