# -----------------------------------------------
# 🔸 VOIDRYN MUSIC — REPOSITORY
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

from pyrogram import filters
from pyrogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from MADARAMUSIC import app


# -----------------------------------------------
# REPOSITORY MESSAGE
# -----------------------------------------------

START_TXT = (
    "🌟 🎶 <b>VOIDRYN MUSIC</b> 🎶 🌟\n\n"
    "✨ Welcome to VOIDRYN MUSIC!\n"
    "💚 Your powerful music streaming assistant.\n\n"
    "<pre>"
    "|| ➡️ STATUS   :  ONLINE\n"
    " ➡️ PROJECT  :  VOIDRYN MUSIC\n"
    " ➡️ VERSION  :  1.0\n"
    " ➡️ PLATFORM :  TELEGRAM ||"
    "</pre>\n\n"
    "🌹 ᴘᴏᴡᴇʀᴇᴅ ʙʏ "
    '<a href="https://t.me/ll_VOIDRYN_DFS_ll">'
    "VOIDRYN</a>\n"
    "💐 🌸 🎀 💚"
)


# -----------------------------------------------
# REPOSITORY BUTTONS
# -----------------------------------------------

BUTTONS = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton(
                text="🌐 NETWORK",
                url="https://t.me/voidryn_is_father",
            ),
            InlineKeyboardButton(
                text="🏠 SUPPORT",
                url="https://t.me/ll_VOIDRYN_DFS_ll",
            ),
        ],
        [
            InlineKeyboardButton(
                text="👑 OWNER",
                url="https://t.me/ll_VOIDRYN_DFS_ll",
            ),
        ],
    ]
)


# -----------------------------------------------
# REPO COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command("repo")
)
async def repo_command(client, message):

    try:
        await message.reply_photo(
            photo="https://i.ibb.co/rRXc8MGR/image.jpg",
            caption=START_TXT,
            reply_markup=BUTTONS,
        )

    except Exception:
        await message.reply_text(
            START_TXT,
            reply_markup=BUTTONS,
        )


# -----------------------------------------------
# END OF VOIDRYN REPOSITORY
# -----------------------------------------------
