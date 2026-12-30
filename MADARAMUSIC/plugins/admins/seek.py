# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters
from pyrogram.types import Message

from MADARAMUSIC import YouTube, app
from MADARAMUSIC.core.call import MADARA
from MADARAMUSIC.misc import db
from MADARAMUSIC.utils import AdminRightsCheck, seconds_to_min
from MADARAMUSIC.utils.inline import close_markup
from config import BANNED_USERS


@app.on_message(
    filters.command(["seek", "cseek", "seekback", "cseekback"])
    & filters.group
    & ~BANNED_USERS
)
@AdminRightsCheck
async def seek_comm(cli, message: Message, _, chat_id):

    if len(message.command) < 2:
        return await message.reply_text(_["admin_20"])

    query = message.command[1].strip()

    if not query.isdigit() or int(query) <= 0:
        return await message.reply_text(_["admin_21"])

    playing = db.get(chat_id)

    if not playing:
        return await message.reply_text(_["queue_2"])

    current = playing[0]

    try:
        duration_seconds = int(current["seconds"])
        duration_played = int(current["played"])
        duration_to_skip = int(query)
        duration = current["dur"]
        file_path = current["file"]

    except (KeyError, TypeError, ValueError, IndexError):
        return await message.reply_text(_["admin_22"])

    if duration_seconds == 0:
        return await message.reply_text(_["admin_22"])

    # seekback and cseekback move backward.
    command = message.command[0].lower()
    is_backward = command.endswith("seekback")

    if is_backward:
        if duration_played - duration_to_skip <= 10:
            return await message.reply_text(
                text=_["admin_23"].format(
                    seconds_to_min(duration_played),
                    duration,
                ),
                reply_markup=close_markup(_),
            )

        to_seek = duration_played - duration_to_skip + 1

    else:
        if duration_seconds - (
            duration_played + duration_to_skip
        ) <= 10:
            return await message.reply_text(
                text=_["admin_23"].format(
                    seconds_to_min(duration_played),
                    duration,
                ),
                reply_markup=close_markup(_),
            )

        to_seek = duration_played + duration_to_skip + 1

    mystic = await message.reply_text(_["admin_24"])

    try:
        if "vid_" in file_path:
            n, file_path = await YouTube.video(
                current["vidid"],
                True,
            )

            if n == 0:
                return await mystic.edit_text(_["admin_22"])

        speed_path = current.get("speed_path")

        if speed_path:
            file_path = speed_path

        if "index_" in file_path:
            file_path = current["vidid"]

        await MADARA.seek_stream(
            chat_id,
            file_path,
            seconds_to_min(to_seek),
            duration,
            current["streamtype"],
        )

        if is_backward:
            db[chat_id][0]["played"] -= duration_to_skip
        else:
            db[chat_id][0]["played"] += duration_to_skip

        await mystic.edit_text(
            text=_["admin_25"].format(
                seconds_to_min(to_seek),
                message.from_user.mention,
            ),
            reply_markup=close_markup(_),
        )

    except Exception:
        await mystic.edit_text(
            _["admin_26"],
            reply_markup=close_markup(_),
        )
