# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters
from pyrogram.types import Message

from MADARAMUSIC import app
from MADARAMUSIC.core.call import MADARA
from MADARAMUSIC.misc import SUDOERS, db
from MADARAMUSIC.utils import AdminRightsCheck
from MADARAMUSIC.utils.database import (
    is_active_chat,
    is_nonadmin_chat,
)
from MADARAMUSIC.utils.decorators.language import languageCB
from MADARAMUSIC.utils.inline import close_markup, speed_markup

from config import BANNED_USERS, adminlist


# -----------------------------------------------
# SPEED CHANGE LOCK
# -----------------------------------------------

checker = set()


# -----------------------------------------------
# SPEED COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(
        [
            "cspeed",
            "speed",
            "cslow",
            "slow",
            "playback",
            "cplayback",
        ]
    )
    & filters.group
    & ~BANNED_USERS
)
@AdminRightsCheck
async def playback(cli, message: Message, _, chat_id):

    playing = db.get(chat_id)

    if not playing:
        return await message.reply_text(_["queue_2"])

    try:
        duration_seconds = int(playing[0]["seconds"])
    except (KeyError, TypeError, ValueError):
        return await message.reply_text(_["admin_27"])

    if duration_seconds == 0:
        return await message.reply_text(_["admin_27"])

    file_path = playing[0]["file"]

    if "downloads" not in str(file_path):
        return await message.reply_text(_["admin_27"])

    keyboard = speed_markup(_, chat_id)

    return await message.reply_text(
        text=_["admin_28"].format(app.mention),
        reply_markup=keyboard,
    )


# -----------------------------------------------
# SPEED CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(r"^SpeedUP")
    & ~BANNED_USERS
)
@languageCB
async def del_back_playlist(client, CallbackQuery, _):

    callback_data = CallbackQuery.data.strip()

    try:
        callback_request = callback_data.split(None, 1)[1]
        chat, speed = callback_request.split("|", 1)
        chat_id = int(chat)
        speed = float(speed)

    except (IndexError, ValueError):
        return await CallbackQuery.answer(
            "❌ Invalid speed request.",
            show_alert=True,
        )

    if speed <= 0 or speed > 3:
        return await CallbackQuery.answer(
            "❌ Invalid playback speed.",
            show_alert=True,
        )

    # -------------------------------------------
    # ACTIVE CHAT CHECK
    # -------------------------------------------

    if not await is_active_chat(chat_id):
        return await CallbackQuery.answer(
            _["general_5"],
            show_alert=True,
        )

    # -------------------------------------------
    # ADMIN CHECK
    # -------------------------------------------

    is_non_admin = await is_nonadmin_chat(chat_id)

    if not is_non_admin:

        if CallbackQuery.from_user.id not in SUDOERS:

            admins = adminlist.get(chat_id)

            if not admins:
                return await CallbackQuery.answer(
                    _["admin_13"],
                    show_alert=True,
                )

            if CallbackQuery.from_user.id not in admins:
                return await CallbackQuery.answer(
                    _["admin_14"],
                    show_alert=True,
                )

    # -------------------------------------------
    # CURRENT PLAYING TRACK
    # -------------------------------------------

    playing = db.get(chat_id)

    if not playing:
        return await CallbackQuery.answer(
            _["queue_2"],
            show_alert=True,
        )

    try:
        duration_seconds = int(playing[0]["seconds"])
        file_path = playing[0]["file"]

    except (KeyError, TypeError, ValueError):
        return await CallbackQuery.answer(
            _["admin_27"],
            show_alert=True,
        )

    if duration_seconds == 0:
        return await CallbackQuery.answer(
            _["admin_27"],
            show_alert=True,
        )

    if "downloads" not in str(file_path):
        return await CallbackQuery.answer(
            _["admin_27"],
            show_alert=True,
        )

    # -------------------------------------------
    # CHECK CURRENT SPEED
    # -------------------------------------------

    current_speed = playing[0].get("speed")

    if current_speed is not None:

        if str(current_speed) == str(speed):

            if speed == 1.0:
                return await CallbackQuery.answer(
                    _["admin_29"],
                    show_alert=True,
                )

    elif speed == 1.0:

        return await CallbackQuery.answer(
            _["admin_29"],
            show_alert=True,
        )

    # -------------------------------------------
    # PREVENT MULTIPLE SPEED CHANGES
    # -------------------------------------------

    if chat_id in checker:
        return await CallbackQuery.answer(
            _["admin_30"],
            show_alert=True,
        )

    checker.add(chat_id)

    try:
        await CallbackQuery.answer(_["admin_31"])

        mystic = await CallbackQuery.edit_message_text(
            text=_["admin_32"].format(
                CallbackQuery.from_user.mention
            )
        )

        await MADARA.speedup_stream(
            chat_id,
            file_path,
            speed,
            playing,
        )

        await mystic.edit_text(
            text=_["admin_34"].format(
                speed,
                CallbackQuery.from_user.mention,
            ),
            reply_markup=close_markup(_),
        )

    except Exception:
        try:
            await CallbackQuery.message.edit_text(
                _["admin_33"],
                reply_markup=close_markup(_),
            )
        except Exception:
            pass

    finally:
        checker.discard(chat_id)


# -----------------------------------------------
# END OF VOIDRYN SPEED
# -----------------------------------------------
