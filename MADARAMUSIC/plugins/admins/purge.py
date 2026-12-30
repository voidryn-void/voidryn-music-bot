# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio

from pyrogram import filters
from pyrogram.enums import ChatType
from pyrogram.errors import MessageDeleteForbidden, RPCError
from pyrogram.types import Message

from MADARAMUSIC import app
from MADARAMUSIC.utils.Madara_ban import admin_filter


BATCH_SIZE = 100


async def delete_message_range(client, message):
    chat_id = message.chat.id
    replied = message.reply_to_message

    if message.chat.type != ChatType.SUPERGROUP:
        await message.reply_text(
            "❌ Message deletion requires a supergroup."
        )
        return False

    if not replied:
        await message.reply_text(
            "⚠️ Reply to a message to start purging."
        )
        return False

    message_ids = list(range(replied.id, message.id))

    if not message_ids:
        await message.reply_text(
            "⚠️ No messages found to delete."
        )
        return False

    try:
        for index in range(0, len(message_ids), BATCH_SIZE):
            batch = message_ids[index:index + BATCH_SIZE]

            await client.delete_messages(
                chat_id=chat_id,
                message_ids=batch,
                revoke=True,
            )

        await message.delete()
        return len(message_ids)

    except MessageDeleteForbidden:
        await message.reply_text(
            "❌ I cannot delete these messages. "
            "Check my delete permissions or message age."
        )
        return False

    except RPCError as error:
        await message.reply_text(
            f"❌ Telegram error: <code>{error}</code>"
        )
        return False

    except Exception as error:
        await message.reply_text(
            f"❌ Unexpected error: <code>{error}</code>"
        )
        return False


@app.on_message(
    filters.command("purge")
    & filters.group
    & admin_filter
)
async def purge(client, msg: Message):

    deleted = await delete_message_range(client, msg)

    if not deleted:
        return

    confirmation = await client.send_message(
        msg.chat.id,
        f"✅ 🗑️ <b>Deleted</b> "
        f"<code>{deleted}</code> <b>messages.</b> 🔥",
    )

    await asyncio.sleep(3)

    try:
        await confirmation.delete()
    except Exception:
        pass


@app.on_message(
    filters.command("spurge")
    & filters.group
    & admin_filter
)
async def spurge(client, msg: Message):

    await delete_message_range(client, msg)


@app.on_message(
    filters.command("del")
    & filters.group
    & admin_filter
)
async def del_msg(client, msg: Message):

    if msg.chat.type != ChatType.SUPERGROUP:
        return await msg.reply_text(
            "❌ Message deletion requires a supergroup."
        )

    if not msg.reply_to_message:
        return await msg.reply_text(
            "⚠️ Reply to a message to delete it."
        )

    try:
        await client.delete_messages(
            chat_id=msg.chat.id,
            message_ids=[
                msg.reply_to_message.id,
                msg.id,
            ],
            revoke=True,
        )

    except MessageDeleteForbidden:
        await msg.reply_text(
            "❌ I don't have permission to delete that message."
        )

    except RPCError as error:
        await msg.reply_text(
            f"❌ Telegram error: <code>{error}</code>"
        )

    except Exception as error:
        await msg.reply_text(
            f"❌ Unexpected error: <code>{error}</code>"
        )
