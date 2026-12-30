# -----------------------------------------------
# 🔸 VOIDRYN MUSIC — MUST JOIN
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import Client, filters
from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    Message,
)
from pyrogram.errors import (
    UserNotParticipant,
    ChatAdminRequired,
    ChatWriteForbidden,
    PeerIdInvalid,
)

from MADARAMUSIC import app


# -----------------------------------------------
# CHANNEL CONFIGURATION
# -----------------------------------------------

MUST_JOIN = "@voidryn_is_father"

CHANNEL_LINK = "https://t.me/voidryn_is_father"


# -----------------------------------------------
# MUST JOIN CHECK
# -----------------------------------------------

@app.on_message(
    filters.incoming
    & filters.private,
    group=-1,
)
async def must_join_channel(
    client: Client,
    msg: Message,
):

    if not msg.from_user:
        return

    # Ignore messages sent by bots.
    if msg.from_user.is_bot:
        return

    try:

        # Check user's channel membership.
        try:
            await client.get_chat_member(
                MUST_JOIN,
                msg.from_user.id,
            )

            # User is already a channel member.
            return

        except UserNotParticipant:
            pass

        # ---------------------------------------
        # JOIN BUTTON
        # ---------------------------------------

        keyboard = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "📢 JOIN CHANNEL",
                        url=CHANNEL_LINK,
                    )
                ],
                [
                    InlineKeyboardButton(
                        "🔄 CHECK AGAIN",
                        callback_data="voidryn_check_join",
                    )
                ],
            ]
        )

        await msg.reply_text(
            (
                "🔒 <b>VOIDRYN MUSIC — JOIN REQUIRED</b>\n\n"
                "To use <b>VOIDRYN MUSIC</b>, you must first "
                "join our official channel.\n\n"
                "📢 Channel: @voidryn_is_father\n\n"
                "After joining, press <b>CHECK AGAIN</b>."
            ),
            reply_markup=keyboard,
        )

        await msg.stop_propagation()

    except (
        ChatAdminRequired,
        PeerIdInvalid,
    ):
        # Bot cannot verify channel membership.
        return

    except ChatWriteForbidden:
        return

    except Exception:
        return


# -----------------------------------------------
# CHECK JOIN CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^voidryn_check_join$")
)
async def check_join_callback(
    client: Client,
    query,
):

    if not query.from_user:
        return await query.answer(
            "Unable to verify your account.",
            show_alert=True,
        )

    try:

        await client.get_chat_member(
            MUST_JOIN,
            query.from_user.id,
        )

        await query.answer(
            "✅ Membership verified! You can use the bot.",
            show_alert=True,
        )

        try:
            await query.message.delete()
        except Exception:
            pass

    except UserNotParticipant:

        await query.answer(
            "❌ You haven't joined the channel yet!",
            show_alert=True,
        )

    except ChatAdminRequired:

        await query.answer(
            "⚠️ Bot needs admin access in the channel.",
            show_alert=True,
        )

    except Exception:

        await query.answer(
            "⚠️ Could not verify membership. Try again later.",
            show_alert=True,
        )


# -----------------------------------------------
# END OF VOIDRYN MUST JOIN
# -----------------------------------------------
