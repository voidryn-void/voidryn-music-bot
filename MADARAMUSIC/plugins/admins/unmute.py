# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters, enums
from pyrogram.types import (
    ChatPermissions,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

from MADARAMUSIC import app
from MADARAMUSIC.utils.Madara_ban import admin_filter


# -----------------------------------------------
# UNMUTE ALL COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command("unmuteall") & admin_filter
)
async def unmute_all(client, message):

    chat_id = message.chat.id

    if message.chat.type == enums.ChatType.PRIVATE:
        return await message.reply_text(
            "⚠️ This command only works in groups."
        )

    try:
        bot = await client.get_chat_member(
            chat_id,
            (await client.get_me()).id,
        )

        if bot.status not in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ) or not bot.privileges.can_restrict_members:

            return await message.reply_text(
                "❌ I need permission to restrict members "
                "to unmute users."
            )

    except Exception:
        return await message.reply_text(
            "❌ Unable to verify bot permissions."
        )

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ Confirm",
                    callback_data=(
                        f"unmuteall:confirm:{chat_id}:"
                        f"{message.from_user.id}"
                    ),
                ),
                InlineKeyboardButton(
                    "❌ Cancel",
                    callback_data=(
                        f"unmuteall:cancel:{chat_id}:"
                        f"{message.from_user.id}"
                    ),
                ),
            ]
        ]
    )

    await message.reply_text(
        "🔊 **VOIDRYN MUSIC - UNMUTE ALL**\n\n"
        "Are you sure you want to remove restrictions "
        "from all restricted members?",
        reply_markup=buttons,
    )


# -----------------------------------------------
# CONFIRM / CANCEL CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(
        r"^unmuteall:(confirm|cancel):(-?\d+):(\d+)$"
    )
)
async def unmuteall_callback(client, query):

    action = query.matches[0].group(1)
    chat_id = int(query.matches[0].group(2))
    requester_id = int(query.matches[0].group(3))

    if query.from_user.id != requester_id:
        return await query.answer(
            "This button is not for you.",
            show_alert=True,
        )

    if query.message.chat.id != chat_id:
        return await query.answer(
            "Invalid group.",
            show_alert=True,
        )

    if action == "cancel":
        await query.message.edit_text(
            "❌ Unmute operation cancelled."
        )
        return await query.answer("Cancelled.")

    try:
        admin = await client.get_chat_member(
            chat_id,
            query.from_user.id,
        )

        if admin.status not in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ):
            return await query.answer(
                "Only group admins can confirm this.",
                show_alert=True,
            )

        bot = await client.get_chat_member(
            chat_id,
            (await client.get_me()).id,
        )

        if bot.status not in (
            enums.ChatMemberStatus.ADMINISTRATOR,
            enums.ChatMemberStatus.OWNER,
        ) or not bot.privileges.can_restrict_members:

            return await query.answer(
                "I don't have permission to unmute members.",
                show_alert=True,
            )

    except Exception:
        return await query.answer(
            "Unable to verify permissions.",
            show_alert=True,
        )

    await query.answer("Unmute process started.")

    await query.message.edit_text(
        "⏳ **VOIDRYN MUSIC**\n\n"
        "Removing member restrictions..."
    )

    success = 0
    failed = 0

    permissions = ChatPermissions(
        can_send_messages=True,
        can_send_audios=True,
        can_send_documents=True,
        can_send_photos=True,
        can_send_videos=True,
        can_send_video_notes=True,
        can_send_voice_notes=True,
        can_send_polls=True,
        can_send_other_messages=True,
        can_add_web_page_previews=True,
        can_invite_users=True,
    )

    try:
        async for member in client.get_chat_members(
            chat_id,
            filter=enums.ChatMembersFilter.RESTRICTED,
        ):

            try:
                await client.restrict_chat_member(
                    chat_id,
                    member.user.id,
                    permissions,
                )
                success += 1

            except Exception:
                failed += 1

        await query.message.edit_text(
            "✅ **UNMUTE PROCESS COMPLETED**\n\n"
            f"👥 Successfully unmuted: `{success}`\n"
            f"❌ Failed: `{failed}`"
        )

    except Exception as error:
        await query.message.edit_text(
            "❌ Unable to complete the unmute process.\n\n"
            f"Successfully unmuted: `{success}`\n"
            f"Failed: `{failed}`\n"
            f"Error: `{error}`"
        )


# -----------------------------------------------
# END OF VOIDRYN UNMUTE ALL
# -----------------------------------------------
