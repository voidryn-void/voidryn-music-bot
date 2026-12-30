# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import os
import base64
import asyncio
import aiohttp

from pyrogram import filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from MADARAMUSIC import app


# -----------------------------------------------
# GOOGLE CUSTOM SEARCH CONFIG
# -----------------------------------------------

GOOGLE_API_KEY = os.getenv("GOOGLE_CSE_API_KEY", "")
GOOGLE_CSE_ID = os.getenv(
    "GOOGLE_CSE_ID",
    "ec8db9e1f9e41e65e",
)

SEARCH_URL = (
    "https://www.googleapis.com/customsearch/v1"
)

TIMEOUT = aiohttp.ClientTimeout(total=20)


# -----------------------------------------------
# HELPERS
# -----------------------------------------------

def encode_query(query):
    return base64.urlsafe_b64encode(
        query.encode("utf-8")
    ).decode("utf-8").rstrip("=")


def decode_query(query):
    padding = "=" * (-len(query) % 4)
    return base64.urlsafe_b64decode(
        query + padding
    ).decode("utf-8")


def make_keyboard(start, query, total_results):

    encoded = encode_query(query)
    buttons = []

    navigation = []

    if start > 1:
        navigation.append(
            InlineKeyboardButton(
                "◀️ Previous",
                callback_data=f"gs|{max(1, start - 10)}|{encoded}",
            )
        )

    if start + 10 <= total_results and start < 91:
        navigation.append(
            InlineKeyboardButton(
                "Next ▶️",
                callback_data=f"gs|{start + 10}|{encoded}",
            )
        )

    if navigation:
        buttons.append(navigation)

    return InlineKeyboardMarkup(buttons) if buttons else None


async def search_google(query, start):

    if not GOOGLE_API_KEY:
        raise ValueError(
            "Google API key is not configured."
        )

    params = {
        "key": GOOGLE_API_KEY,
        "cx": GOOGLE_CSE_ID,
        "q": query,
        "start": start,
        "num": 10,
    }

    async with aiohttp.ClientSession(
        timeout=TIMEOUT
    ) as session:

        async with session.get(
            SEARCH_URL,
            params=params,
        ) as response:

            data = await response.json()

            if response.status != 200:
                error = data.get("error", {})
                raise ValueError(
                    error.get(
                        "message",
                        "Google Search API request failed.",
                    )
                )

            return data


def format_results(data):

    items = data.get("items", [])

    if not items:
        return "❌ No results found."

    result = "🔎 **VOIDRYN MUSIC — SEARCH RESULTS**\n\n"
    seen_links = set()

    for item in items:

        title = item.get("title", "Untitled")
        link = item.get("link", "")

        if not link or link in seen_links:
            continue

        seen_links.add(link)

        result += (
            f"📌 **{title}**\n"
            f"{link}\n\n"
        )

    return result or "❌ No results found."


# -----------------------------------------------
# SEARCH COMMAND
# -----------------------------------------------

@app.on_message(filters.command("tg"))
async def search_command(client, message):

    if len(message.command) < 2:
        return await message.reply_text(
            "🔎 Usage: `/tg search query`"
        )

    query = message.text.split(None, 1)[1].strip()

    if len(query) > 32:
        return await message.reply_text(
            "⚠️ Search query maximum 32 characters rakho."
        )

    msg = await message.reply_text(
        "⏳ Searching Google..."
    )

    try:

        data = await search_google(query, 1)

        items = data.get("items", [])

        if not items:
            return await msg.edit_text(
                "❌ No results found."
            )

        total = int(
            data.get(
                "searchInformation", {}
            ).get("totalResults", 0)
        )

        await msg.edit_text(
            format_results(data),
            reply_markup=make_keyboard(
                1,
                query,
                total,
            ),
            disable_web_page_preview=True,
        )

    except Exception as error:

        await msg.edit_text(
            f"❌ Search failed: {error}"
        )


# -----------------------------------------------
# PREVIOUS / NEXT CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(r"^gs\|(\d+)\|([A-Za-z0-9_\-]+)$")
)
async def search_navigation(client, query):

    try:

        start = int(query.matches[0].group(1))
        search_query = decode_query(
            query.matches[0].group(2)
        )

        if start < 1 or start > 91:
            return await query.answer(
                "No more results.",
                show_alert=True,
            )

        await query.answer("Loading results...")

        data = await search_google(
            search_query,
            start,
        )

        items = data.get("items", [])

        if not items:
            return await query.answer(
                "No more results found.",
                show_alert=True,
            )

        total = int(
            data.get(
                "searchInformation", {}
            ).get("totalResults", 0)
        )

        await query.message.edit_text(
            format_results(data),
            reply_markup=make_keyboard(
                start,
                search_query,
                total,
            ),
            disable_web_page_preview=True,
        )

    except Exception as error:

        await query.answer(
            f"Search failed: {error}",
            show_alert=True,
        )


# -----------------------------------------------
# END OF VOIDRYN GROUP SEARCH
# -----------------------------------------------
