# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters
from pyrogram.types import Message

from MADARAMUSIC import app
from MADARAMUSIC.core.call import MADARA
from MADARAMUSIC.utils.database import is_music_playing, music_off
from MADARAMUSIC.utils.decorators import AdminRightsCheck
from MADARAMUSIC.utils.inline import close_markup
from config import BANNED_USERS


@app.on_message(
    filters.command(["pause", "cpause"])
    & filters.group
    & ~BANNED_USERS
)
@AdminRightsCheck
async def pause_admin(cli, message: Message, _, chat_id):

    if not await is_music_playing(chat_id):
        return await message.reply_text(_["admin_1"])

    try:
        await MADARA.pause_stream(chat_id)
        await music_off(chat_id)

        return await message.reply_text(
            _["admin_2"].format(message.from_user.mention),
            reply_markup=close_markup(_),
        )

    except Exception:
        return await message.reply_text(
            "❌ Unable to pause the music right now."
        )
