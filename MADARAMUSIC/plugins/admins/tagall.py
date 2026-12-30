# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio
import random
import re

from pyrogram import filters
from pyrogram.enums import ChatMembersFilter, ParseMode
from pyrogram.errors import FloodWait

from MADARAMUSIC import app


# -----------------------------------------------
# SETTINGS
# -----------------------------------------------

SPAM_CHATS = set()

MAX_TAGS = 10
BATCH_SIZE = 5
SEND_DELAY = 4


# -----------------------------------------------
# EMOJI COLLECTION
# -----------------------------------------------

EMOJI = [
    "🦋🌸💐🌷",
    "🥀🌷🌹🌺",
    "❤️💚💙💜",
    "💓💕💞💗",
    "🌸💐🌺🌹",
    "🍎🍓🍒🍑",
    "🍬🍭🧁🎂",
    "🍁🌾💮🍂",
    "🌷🏵️🌸🌺",
    "🎉🎊🎈🎀",
    "🦅🦜🕊️🦢",
    "🐬🦭🐋🐳",
]


# -----------------------------------------------
# TEXT CLEANER
# -----------------------------------------------

def clean_text(text):

    if not text:
        return ""

    return re.sub(
        r"([_*`])",
        r"\\\1",
        text,
    )


# -----------------------------------------------
# ADMIN CHECK
# -----------------------------------------------

async def is_admin(chat_id, user_id):

    if not user_id:
        return False

    try:
        member = await app.get_chat_member(
            chat_id,
            user_id,
        )

        return member.status in (
            "administrator",
            "owner",
        )

    except Exception:
        return False


# -----------------------------------------------
# MEMBER PROCESSOR
# -----------------------------------------------

async def process_members(
    chat_id,
    members,
    text=None,
    replied=None,
):

    tagged_members = 0
    user_text = ""

    emoji_sequence = random.choice(EMOJI)

    for member in members:

        if chat_id not in SPAM_CHATS:
            break

        user = member.user

        if user.is_deleted or user.is_bot:
            continue

        if tagged_members >= MAX_TAGS:
            break

        emoji = random.choice(emoji_sequence)

        user_text += (
            f"[{emoji}](tg://user?id={user.id}) "
        )

        tagged_members += 1

        if tagged_members % BATCH_SIZE == 0:

            try:

                if replied:

                    await replied.reply_text(
                        user_text,
                        disable_web_page_preview=True,
                        parse_mode=ParseMode.MARKDOWN,
                    )

                else:

                    await app.send_message(
                        chat_id,
                        f"{text}\n\n{user_text}",
                        disable_web_page_preview=True,
                        parse_mode=ParseMode.MARKDOWN,
                    )

                user_text = ""

                await asyncio.sleep(SEND_DELAY)

            except FloodWait as error:

                await asyncio.sleep(error.value)

            except Exception:
                break

    # Send remaining members.
    if user_text and chat_id in SPAM_CHATS:

        try:

            if replied:

                await replied.reply_text(
                    user_text,
                    disable_web_page_preview=True,
                    parse_mode=ParseMode.MARKDOWN,
                )

            else:

                await app.send_message(
                    chat_id,
                    f"{text}\n\n{user_text}",
                    disable_web_page_preview=True,
                    parse_mode=ParseMode.MARKDOWN,
                )

        except FloodWait as error:
            await asyncio.sleep(error.value)

        except Exception:
            pass

    return tagged_members


# -----------------------------------------------
# TAG ALL MEMBERS
# -----------------------------------------------

@app.on_message(
    filters.command(
        ["all", "allmention", "mentionall", "tagall"],
        prefixes=["/", "@"],
    )
)
async def tag_all_users(client, message):

    if not message.from_user:
        return

    chat_id = message.chat.id

    if not await is_admin(
        chat_id,
        message.from_user.id,
    ):
        return await message.reply_text(
            "🚫 Only group admins can use this command."
        )

    if chat_id in SPAM_CHATS:
        return await message.reply_text(
            "⚠️ A tagging process is already running."
        )

    replied = message.reply_to_message

    if len(message.command) < 2 and not replied:
        return await message.reply_text(
            "👑 Usage: /tagall Your message\n"
            "Or reply to a message with /tagall."
        )

    text = None

    if not replied:
        text = clean_text(
            message.text.split(None, 1)[1]
        )

    SPAM_CHATS.add(chat_id)

    try:

        members = []

        async for member in app.get_chat_members(chat_id):

            members.append(member)

            if len(members) >= MAX_TAGS:
                break

        tagged = await process_members(
            chat_id,
            members,
            text=text,
            replied=replied,
        )

        await app.send_message(
            chat_id,
            (
                "✅ **VOIDRYN TAGGING COMPLETED**\n\n"
                f"🌟 Members tagged: `{tagged}`"
            ),
        )

    except FloodWait as error:

        await asyncio.sleep(error.value)

    except Exception as error:

        await message.reply_text(
            f"❌ Tagging error: {error}"
        )

    finally:

        SPAM_CHATS.discard(chat_id)


# -----------------------------------------------
# TAG ADMINS
# -----------------------------------------------

@app.on_message(
    filters.command(
        ["admintag", "adminmention", "admins", "report"],
        prefixes=["/", "@"],
    )
)
async def tag_all_admins(client, message):

    if not message.from_user:
        return

    chat_id = message.chat.id

    if not await is_admin(
        chat_id,
        message.from_user.id,
    ):
        return await message.reply_text(
            "🚫 Only group admins can use this command."
        )

    if chat_id in SPAM_CHATS:
        return await message.reply_text(
            "⚠️ A tagging process is already running."
        )

    replied = message.reply_to_message

    if len(message.command) < 2 and not replied:
        return await message.reply_text(
            "👑 Usage: /admintag Your message\n"
            "Or reply to a message with /admintag."
        )

    text = None

    if not replied:
        text = clean_text(
            message.text.split(None, 1)[1]
        )

    SPAM_CHATS.add(chat_id)

    try:

        members = []

        async for member in app.get_chat_members(
            chat_id,
            filter=ChatMembersFilter.ADMINISTRATORS,
        ):

            members.append(member)

            if len(members) >= MAX_TAGS:
                break

        tagged = await process_members(
            chat_id,
            members,
            text=text,
            replied=replied,
        )

        await app.send_message(
            chat_id,
            (
                "✅ **VOIDRYN ADMIN TAGGING COMPLETED**\n\n"
                f"👑 Admins tagged: `{tagged}`"
            ),
        )

    except FloodWait as error:

        await asyncio.sleep(error.value)

    except Exception as error:

        await message.reply_text(
            f"❌ Admin tagging error: {error}"
        )

    finally:

        SPAM_CHATS.discard(chat_id)


# -----------------------------------------------
# CANCEL TAGGING
# -----------------------------------------------

@app.on_message(
    filters.command(
        [
            "stopmention",
            "cancel",
            "cancelmention",
            "offmention",
            "mentionoff",
            "cancelall",
        ],
        prefixes=["/", "@"],
    )
)
async def cancelcmd(client, message):

    if not message.from_user:
        return

    chat_id = message.chat.id

    if not await is_admin(
        chat_id,
        message.from_user.id,
    ):
        return await message.reply_text(
            "🚫 Only group admins can use this command."
        )

    if chat_id not in SPAM_CHATS:
        return await message.reply_text(
            "⚠️ No tagging process is currently running."
        )

    SPAM_CHATS.discard(chat_id)

    return await message.reply_text(
        "✅ VOIDRYN tagging process stopped!"
    )


# -----------------------------------------------
# END OF VOIDRYN TAGALL
# -----------------------------------------------
