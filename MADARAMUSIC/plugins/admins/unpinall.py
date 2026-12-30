# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters, enums
from pyrogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from MADARAMUSIC import app


# -----------------------------------------------
# INDIVIDUAL UNPIN CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(r"^unpin")
)
async def unpin_callback(client, query):

    user_id = query.from_user.id
    chat_id = query.message.chat.id

    try:
        member = await client.get_chat_member(
            chat_id,
            user_id,
        )

        if member.status not in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ):
            return await query.answer(
                "🚫 You don't have permission to unpin messages.",
                show_alert=True,
            )

        if (
            member.status != enums.ChatMemberStatus.OWNER
            and not member.privileges.can_pin_messages
        ):
            return await query.answer(
                "🚫 You don't have permission to unpin messages.",
                show_alert=True,
            )

    except Exception:
        return await query.answer(
            "Unable to verify your permissions.",
            show_alert=True,
        )

    parts = query.data.split("=", 1)

    if len(parts) != 2:
        return await query.answer(
            "Invalid callback.",
            show_alert=True,
        )

    value = parts[1]

    if value == "yes":
        try:
            await client.unpin_all_chat_messages(chat_id)

            await query.message.edit_text(
                "✅ Successfully unpinned all messages."
            )

        except Exception:
            await query.answer(
                "❌ Unable to unpin all messages.",
                show_alert=True,
            )

        return

    if value == "no":
        await query.message.edit_text(
            "❌ Unpin operation cancelled."
        )
        return

    try:
        message_id = int(value)

        await client.unpin_chat_message(
            chat_id,
            message_id,
        )

        await query.message.edit_text(
            "✅ Message unpinned successfully."
        )

    except Exception:
        await query.answer(
            "❌ Unable to unpin this message.",
            show_alert=True,
        )


# -----------------------------------------------
# UNPIN ALL COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command("unpinall") & filters.group
)
async def unpin_command_handler(client, message):

    if not message.from_user:
        return

    chat_id = message.chat.id
    admin_id = message.from_user.id

    try:
        member = await client.get_chat_member(
            chat_id,
            admin_id,
        )

        if member.status not in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ):
            return await message.reply_text(
                "🚫 You don't have permission to unpin messages."
            )

        if (
            member.status != enums.ChatMemberStatus.OWNER
            and not member.privileges.can_pin_messages
        ):
            return await message.reply_text(
                "🚫 You don't have permission to unpin messages."
            )

    except Exception:
        return await message.reply_text(
            "❌ Unable to verify admin permissions."
        )

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ YES",
                    callback_data=f"unpinall=yes",
                ),
                InlineKeyboardButton(
                    "❌ NO",
                    callback_data=f"unpinall=no",
                ),
            ]
        ]
    )

    # Store requester ID in callback data
    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ YES",
                    callback_data=f"unpinall=yes:{admin_id}",
                ),
                InlineKeyboardButton(
                    "❌ NO",
                    callback_data=f"unpinall=no:{admin_id}",
                ),
            ]
        ]
    )

    await message.reply_text(
        "⚠️ **VOIDRYN MUSIC — UNPIN ALL**\n\n"
        "Are you sure you want to unpin all pinned "
        "messages in this group?",
        reply_markup=keyboard,
    )


# -----------------------------------------------
# SECURE CONFIRMATION CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(r"^unpinall=(yes|no):(\d+)$")
)
async def unpinall_confirmation(client, query):

    action = query.matches[0].group(1)
    requester_id = int(query.matches[0].group(2))
    chat_id = query.message.chat.id

    if query.from_user.id != requester_id:
        return await query.answer(
            "This confirmation is not for you.",
            show_alert=True,
        )

    try:
        member = await client.get_chat_member(
            chat_id,
            query.from_user.id,
        )

        if member.status not in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ):
            return await query.answer(
                "Admin permission required.",
                show_alert=True,
            )

        if (
            member.status != enums.ChatMemberStatus.OWNER
            and not member.privileges.can_pin_messages
        ):
            return await query.answer(
                "Pin permission required.",
                show_alert=True,
            )

    except Exception:
        return await query.answer(
            "Unable to verify permissions.",
            show_alert=True,
        )

    if action == "no":
        await query.message.edit_text(
            "❌ Unpin operation cancelled."
        )
        return await query.answer("Cancelled.")

    await query.answer("Unpinning all messages...")

    try:
        await client.unpin_all_chat_messages(chat_id)

        await query.message.edit_text(
            "✅ **VOIDRYN MUSIC**\n\n"
            "All pinned messages have been unpinned."
        )

    except Exception:
        await query.message.edit_text(
            "❌ Unable to unpin all messages. "
            "Please check the bot's permissions."
        )


# -----------------------------------------------
# END OF VOIDRYN UNPIN ALL
# -----------------------------------------------
