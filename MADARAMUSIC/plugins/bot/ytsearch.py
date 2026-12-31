# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import logging

from pyrogram import filters
from pyrogram.types import Message
from youtube_search import YoutubeSearch

from MADARAMUSIC import app


LOGGER = logging.getLogger(__name__)


@app.on_message(filters.command("search"))
async def ytsearch(_, message: Message):
    if len(message.command) < 2:
        await message.reply_text(
            "» Please provide a YouTube search query.\n"
            "Example: `/search Arijit Singh songs`"
        )
        return

    query = message.text.split(None, 1)[1].strip()

    if not query:
        await message.reply_text("» Search query cannot be empty.")
        return

    status = await message.reply_text("» Searching YouTube...")

    try:
        results = YoutubeSearch(query, max_results=5).to_dict()

        if not results:
            await status.edit_text("» No YouTube results found.")
            return

        response = f"**YouTube Search Results for:** `{query}`\n\n"

        for index, result in enumerate(results, start=1):
            title = result.get("title", "Unknown")
            duration = result.get("duration", "Unknown")
            views = result.get("views", "Unknown")
            channel = result.get("channel", "Unknown")
            url_suffix = result.get("url_suffix", "")

            if url_suffix.startswith("/"):
                url = f"https://www.youtube.com{url_suffix}"
            else:
                url = f"https://www.youtube.com/watch?v={url_suffix}"

            response += (
                f"**{index}. {title}**\n"
                f"**Duration:** {duration}\n"
                f"**Views:** {views}\n"
                f"**Channel:** {channel}\n"
                f"**Link:** {url}\n\n"
            )

        await status.edit_text(
            response,
            disable_web_page_preview=True
        )

    except Exception as error:
        LOGGER.exception("YouTube search failed: %s", error)
        await status.edit_text(
            "» YouTube search failed. Please try again later."
        )
