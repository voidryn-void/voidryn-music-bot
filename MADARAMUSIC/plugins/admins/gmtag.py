# -----------------------------------------------
# VOIDRYN MUSIC
# Developed & Owned by: VOIDRYN
# Copyright (c) 2026
# -----------------------------------------------

import asyncio
import random

from pyrogram import filters
from pyrogram.enums import ChatType, ChatMemberStatus
from pyrogram.errors import UserNotParticipant
from MADARAMUSIC import app

spam_chats = set()
MAX_MENTIONS_PER_RUN = 10
SEND_DELAY = 4

EMOJI = [
    "🦋🌸🧋🍬🫖", "🥀🌷🌹🌺💐", "🌸🌿💮🌱🌵",
    "❤️💚💙💜🖤", "💓💕💞💗💖", "🎉🎊🎈🎂🎀",
    "🦅🦜🕊️🦤🦢", "🐬🦭🦈🐋🐳",
]

TAGMES = [
    "➠ ɢᴏᴏᴅ ɴɪɢʜᴛ 🌚",
    "➠ ᴄʜᴜᴘ ᴄʜᴀᴘ sᴏ ᴊᴀ 🙊",
    "➠ ɢɴ sᴅ ᴛᴄ.. 🙂",
    "➠ ɢᴏᴏᴅ ɴɪɢʜᴛ, sᴡᴇᴇᴛ ᴅʀᴇᴀᴍs ✨",
    "➠ ᴍᴀʏ ᴀʟʟ ʏᴏᴜʀ ᴅʀᴇᴀᴍs ᴄᴏᴍᴇ ᴛʀᴜᴇ ❤️",
]

VC_TAG = [
    "➠ ɢᴏᴏᴅ ᴍᴏʀɴɪɴɢ, ᴋᴇsᴇ ʜᴏ 🐱",
    "➠ ɢᴍ, sᴜʙʜᴀ ʜᴏ ɢʏɪ 🌤️",
    "➠ ɢᴍ ᴅᴏsᴛ, ᴄᴏғғᴇᴇ/ᴛᴇᴀ ᴋʏᴀ ʟᴏɢᴇ ☕",
    "➠ ɢᴏᴏᴅ ᴍᴏʀɴɪɴɢ, ʜᴀᴠᴇ ᴀ ɴɪᴄᴇ ᴅᴀʏ 🌄",
]


async def is_group_admin(client, message):
    if not message.from_user:
        return False
    try:
        member = await client.get_chat_member(
            message.chat.id, message.from_user.id
        )
        return member.status in (
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.OWNER,
        )
    except UserNotParticipant:
        return False
    except Exception:
        return False


async def run_member_tags(client, message, template_list, custom_text=None,
                          reply_target=None):
    chat_id = message.chat.id

    if message.chat.type == ChatType.PRIVATE:
        return await message.reply_text("⚠️ This command is only for groups.")

    if not await is_group_admin(client, message):
        return await message.reply_text(
            "🚫 Only group admins can use member tagging."
        )

    if chat_id in spam_chats:
        return await message.reply_text(
            "⚠️ A tagging process is already running. Use /gmstop to stop it."
        )

    spam_chats.add(chat_id)
    sent = 0
    mentions = []

    try:
        async for member in client.get_chat_members(chat_id):
            if chat_id not in spam_chats or sent >= MAX_MENTIONS_PER_RUN:
                break
            user = member.user
            if not user or user.is_bot:
                continue

            mentions.append(
                f'<a href="tg://user?id={user.id}">{user.first_name}</a>'
            )
            sent += 1

            # Send in small batches to avoid flooding the group.
            if len(mentions) >= 5:
                suffix = custom_text or random.choice(template_list)
                text = " ".join(mentions) + "\n\n" + suffix
                if reply_target:
                    await reply_target.reply_text(text, disable_web_page_preview=True)
                else:
                    await client.send_message(
                        chat_id, text, disable_web_page_preview=True
                    )
                mentions.clear()
                await asyncio.sleep(SEND_DELAY)

        if mentions and chat_id in spam_chats:
            suffix = custom_text or random.choice(template_list)
            text = " ".join(mentions) + "\n\n" + suffix
            if reply_target:
                await reply_target.reply_text(text, disable_web_page_preview=True)
            else:
                await client.send_message(
                    chat_id, text, disable_web_page_preview=True
                )

        if chat_id in spam_chats:
            await message.reply_text(
                f"✅ Tagging finished. Mentioned {sent} members "
                f"(limit: {MAX_MENTIONS_PER_RUN})."
            )
        else:
            await message.reply_text("✅ Mention process stopped.")
    except Exception as e:
        await message.reply_text(f"⚠️ Tagging stopped: {e}")
    finally:
        spam_chats.discard(chat_id)


@app.on_message(
    filters.command(["gntag", "tagmember"], prefixes=["/", "@", "#"])
)
async def mentionall(client, message):
    if message.reply_to_message:
        if len(message.command) > 1:
            return await message.reply_text(
                "Usage: reply to a message with /gntag, or use /gntag your text."
            )
        return await run_member_tags(
            client, message, EMOJI, reply_target=message.reply_to_message
        )

    if len(message.command) < 2:
        return await message.reply_text(
            "Usage: /gntag your message"
        )

    custom_text = message.text.split(maxsplit=1)[1]
    await run_member_tags(client, message, TAGMES, custom_text=custom_text)


@app.on_message(filters.command(["gmtag"], prefixes=["/", "@", "#"]))
async def mention_allvc(client, message):
    await run_member_tags(client, message, VC_TAG)


@app.on_message(filters.command(["gmstop", "gnstop", "cancel"]))
async def cancel_spam(client, message):
    chat_id = message.chat.id
    if chat_id not in spam_chats:
        return await message.reply_text("⚠️ No tagging process is running.")

    if not await is_group_admin(client, message):
        return await message.reply_text(
            "🚫 Only group admins can stop the tagging process."
        )

    spam_chats.discard(chat_id)
    await message.reply_text("✅ Mention process stop requested.")
