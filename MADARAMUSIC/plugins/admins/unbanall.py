# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters, enums
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from MADARAMUSIC import app
from MADARAMUSIC.utils.Madara_ban import admin_filter


# -----------------------------------------------
# UNBAN ALL COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command("unbanall") & admin_filter
)
async def unban_all(client, message):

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
                "to unban users."
            )

    except Exception:
        return await message.reply_text(
            "❌ Unable to verify my admin permissions."
        )

    buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ Confirm",
                    callback_data=(
                        f"unbanall:confirm:{chat_id}:"
                        f"{message.from_user.id}"
                    ),
                ),
                InlineKeyboardButton(
                    "❌ Cancel",
                    callback_data=(
                        f"unbanall:cancel:{chat_id}:"
                        f"{message.from_user.id}"
                    ),
                ),
            ]
        ]
    )

    await message.reply_text(
        "⚠️ **VOIDRYN MUSIC - UNBAN ALL**\n\n"
        "Are you sure you want to unban all banned "
        "members in this group?",
        reply_markup=buttons,
    )


# -----------------------------------------------
# CONFIRM / CANCEL CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(r"^unbanall:(confirm|cancel):(-?\d+):(\d+)$")
)
async def unbanall_callback(client, query):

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
            "❌ Unban operation cancelled."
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
                "I don't have permission to unban members.",
                show_alert=True,
            )

    except Exception:
        return await query.answer(
            "Unable to verify permissions.",
            show_alert=True,
        )

    await query.answer("Unban process started.")

    await query.message.edit_text(
        "⏳ **VOIDRYN MUSIC**\n\n"
        "Unbanning members..."
    )

    success = 0
    failed = 0

    try:
        async for member in client.get_chat_members(
            chat_id,
            filter=enums.ChatMembersFilter.BANNED,
        ):

            try:
                await client.unban_chat_member(
                    chat_id,
                    member.user.id,
                    only_if_banned=True,
                )
                success += 1

            except Exception:
                failed += 1

        await query.message.edit_text(
            "✅ **UNBAN PROCESS COMPLETED**\n\n"
            f"👥 Successfully unbanned: `{success}`\n"
            f"❌ Failed: `{failed}`"
        )

    except Exception as error:
        await query.message.edit_text(
            "❌ Unable to complete the unban process.\n\n"
            f"Successfully unbanned: `{success}`\n"
            f"Failed: `{failed}`\n"
            f"Error: `{error}`"
        )


# -----------------------------------------------
# END OF VOIDRYN UNBAN ALL
# -----------------------------------------------
