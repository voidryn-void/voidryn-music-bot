# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters
from pyrogram.types import Message

from MADARAMUSIC import app
from MADARAMUSIC.utils.database import get_loop, set_loop
from MADARAMUSIC.utils.decorators import AdminRightsCheck
from MADARAMUSIC.utils.inline import close_markup
from config import BANNED_USERS


@app.on_message(
    filters.command(["loop", "cloop"])
    & filters.group
    & ~BANNED_USERS
)
@AdminRightsCheck
async def admins(cli, message: Message, _, chat_id):
    usage = _["admin_17"]

    if len(message.command) != 2:
        return await message.reply_text(usage)

    state = message.command[1].strip()

    if state.isdigit():
        state = int(state)

        if not 1 <= state <= 10:
            return await message.reply_text(usage)

        current_loop = await get_loop(chat_id)

        if current_loop != 0:
            state = min(current_loop + state, 10)

        await set_loop(chat_id, state)

        return await message.reply_text(
            text=_["admin_18"].format(
                state,
                message.from_user.mention,
            ),
            reply_markup=close_markup(_),
        )

    if state.lower() == "enable":
        await set_loop(chat_id, 10)

        return await message.reply_text(
            text=_["admin_18"].format(
                10,
                message.from_user.mention,
            ),
            reply_markup=close_markup(_),
        )

    if state.lower() == "disable":
        await set_loop(chat_id, 0)

        return await message.reply_text(
            text=_["admin_19"].format(
                message.from_user.mention,
            ),
            reply_markup=close_markup(_),
        )

    return await message.reply_text(usage)
