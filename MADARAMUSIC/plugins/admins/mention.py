# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio

from pyrogram import filters
from pyrogram.enums import ChatType

from MADARAMUSIC import app
from MADARAMUSIC.utils.Madara_ban import admin_filter


SPAM_CHATS = set()

MAX_MENTIONS = 20
BATCH_SIZE = 5
SEND_DELAY = 2


@app.on_message(
    filters.command(["mention", "all"])
    & filters.group
    & admin_filter
)
async def tag_all_users(client, message):

    chat_id = message.chat.id
    replied = message.reply_to_message

    if chat_id in SPAM_CHATS:
        return await message.reply_text(
            "⚠️ A tagging process is already running!"
        )

    if len(message.command) < 2 and not replied:
        return await message.reply_text(
            "👑 Reply to a message or provide text to mention group members."
        )

    custom_text = None

    if not replied:
        custom_text = message.text.split(None, 1)[1].strip()

    SPAM_CHATS.add(chat_id)

    try:
        mentions = []
        count = 0

        async for member in client.get_chat_members(chat_id):

            if chat_id not in SPAM_CHATS:
                break

            user = member.user

            if user.is_bot:
                continue

            mentions.append(
                f"⊚ [{user.first_name}](tg://user?id={user.id})"
            )

            count += 1

            if len(mentions) >= BATCH_SIZE:
                text = "\n".join(mentions)

                if custom_text:
                    text = f"{custom_text}\n\n{text}"

                if replied:
                    await replied.reply_text(text)
                else:
                    await client.send_message(chat_id, text)

                mentions.clear()

                if count >= MAX_MENTIONS:
                    break

                await asyncio.sleep(SEND_DELAY)

        if mentions and chat_id in SPAM_CHATS:
            text = "\n".join(mentions)

            if custom_text:
                text = f"{custom_text}\n\n{text}"

            if replied:
                await replied.reply_text(text)
            else:
                await client.send_message(chat_id, text)

        if chat_id in SPAM_CHATS:
            await message.reply_text(
                f"✅ Mention process completed. Members tagged: {count}"
            )
        else:
            await message.reply_text(
                f"⚠️ Mention process stopped. Members tagged: {count}"
            )

    except Exception as e:
        await message.reply_text(
            f"❌ Mention failed: {e}"
        )

    finally:
        SPAM_CHATS.discard(chat_id)


@app.on_message(
    filters.command("alloff")
    & filters.group
    & admin_filter
)
async def cancelcmd(client, message):

    chat_id = message.chat.id

    if chat_id in SPAM_CHATS:
        SPAM_CHATS.discard(chat_id)

        return await message.reply_text(
            "✅ Tagging process successfully stopped!"
        )

    return await message.reply_text(
        "⚠️ No tagging process is running!"
    )
