# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters
from pyrogram.types import Message

from MADARAMUSIC import app
from MADARAMUSIC.core.call import MADARA
from MADARAMUSIC.utils.database import set_loop
from MADARAMUSIC.utils.decorators import AdminRightsCheck
from MADARAMUSIC.utils.inline import close_markup

from config import BANNED_USERS


# -----------------------------------------------
# STOP MUSIC COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(
        ["end", "stop", "cend", "cstop"],
        prefixes=["/", "!", "%", ",", "", ".", "@", "#"],
    )
    & filters.group
    & ~BANNED_USERS
)
@AdminRightsCheck
async def stop_music(cli, message: Message, _, chat_id):

    # Ignore extra arguments.
    if len(message.command) != 1:
        return

    try:
        # Stop current voice chat stream.
        await MADARA.stop_stream(chat_id)

        # Disable loop mode.
        await set_loop(chat_id, 0)

        # Confirm stop.
        return await message.reply_text(
            _["admin_5"].format(
                message.from_user.mention
            ),
            reply_markup=close_markup(_),
        )

    except Exception:
        return await message.reply_text(
            "❌ Unable to stop the music right now."
        )


# -----------------------------------------------
# END OF VOIDRYN STOP
# -----------------------------------------------
