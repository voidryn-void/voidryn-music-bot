# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import random

from pyrogram import filters
from pyrogram.types import Message

from MADARAMUSIC import app
from MADARAMUSIC.misc import db
from MADARAMUSIC.utils.decorators import AdminRightsCheck
from MADARAMUSIC.utils.inline import close_markup
from config import BANNED_USERS


# -----------------------------------------------
# SHUFFLE COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(["shuffle", "cshuffle"])
    & filters.group
    & ~BANNED_USERS
)
@AdminRightsCheck
async def admins(client, message: Message, _, chat_id):

    queue = db.get(chat_id)

    if not queue:
        return await message.reply_text(
            _["queue_2"]
        )

    if len(queue) < 2:
        return await message.reply_text(
            _["admin_15"],
            reply_markup=close_markup(_),
        )

    try:
        # Keep the currently playing track at position 0.
        current_track = queue[0]

        # Shuffle only the upcoming tracks.
        upcoming_tracks = queue[1:]
        random.shuffle(upcoming_tracks)

        # Update the original queue.
        queue[1:] = upcoming_tracks

        return await message.reply_text(
            _["admin_16"].format(
                message.from_user.mention
            ),
            reply_markup=close_markup(_),
        )

    except Exception:
        return await message.reply_text(
            "❌ Unable to shuffle the queue right now.",
            reply_markup=close_markup(_),
        )


# -----------------------------------------------
# END OF VOIDRYN SHUFFLE
# -----------------------------------------------
