# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio

from pyrogram import filters
from pyrogram.errors import FloodWait

from MADARAMUSIC import app
from config import OWNER_ID


# -----------------------------------------------
# BOT LIST
# -----------------------------------------------

BOT_LIST = [
    "StrangerSuperbot",
    "zmnrobot",
    "SapnaMusicRobot",
    "ITZ_MERADHIKABOT",
    "StrangerHackBot",
]


# -----------------------------------------------
# BOT STATUS CHECK
# -----------------------------------------------

@app.on_message(
    filters.command("botschk") & filters.user(OWNER_ID)
)
async def bots_chk(client, message):

    status_msg = await message.reply_text(
        "⏳ **VOIDRYN MUSIC**\n\n"
        "Checking configured bot profiles..."
    )

    response = (
        "🤖 **VOIDRYN MUSIC — BOT CHECKER**\n\n"
    )

    reachable = 0
    unavailable = 0

    for bot_username in BOT_LIST:

        try:
            bot = await client.get_users(bot_username)

            if not bot.is_bot:
                response += (
                    f"╭ **{bot_username}**\n"
                    "╰ Status: ❌ Not a bot account\n\n"
                )
                unavailable += 1
                continue

            response += (
                f"╭ [{bot.first_name}]"
                f"(tg://user?id={bot.id})\n"
                "╰ Status: ✅ Profile reachable\n\n"
            )

            reachable += 1

        except FloodWait as e:
            await asyncio.sleep(e.value)

            response += (
                f"╭ **{bot_username}**\n"
                "╰ Status: ⚠️ Telegram rate limit\n\n"
            )

        except Exception:
            response += (
                f"╭ **{bot_username}**\n"
                "╰ Status: ❌ Unavailable\n\n"
            )

            unavailable += 1

        await asyncio.sleep(0.5)

    response += (
        "━━━━━━━━━━━━━━━━━━\n"
        f"✅ Reachable: `{reachable}`\n"
        f"❌ Unavailable: `{unavailable}`\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "ℹ️ Profile reachability does not confirm "
        "whether a bot is currently online."
    )

    await status_msg.edit_text(response)


# -----------------------------------------------
# END OF VOIDRYN BOT CHECKER
# -----------------------------------------------
