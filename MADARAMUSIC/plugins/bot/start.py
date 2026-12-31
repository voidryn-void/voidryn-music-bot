# -----------------------------------------------
# 🔸 VOIDRYN MUSIC — START SYSTEM
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio
import random
import time
import yt_dlp

import config

from pyrogram import filters
from pyrogram.enums import ChatType
from pyrogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

from MADARAMUSIC import app
from MADARAMUSIC.misc import _boot_
from MADARAMUSIC.plugins.sudo.sudoers import sudoers_list
from MADARAMUSIC.utils import bot_sys_stats

from MADARAMUSIC.utils.database import (
    add_served_chat,
    add_served_user,
    blacklisted_chats,
    get_lang,
    get_served_chats,
    get_served_users,
    is_banned_user,
    is_on_off,
)

from MADARAMUSIC.core.mongo import mongodb as db

from MADARAMUSIC.utils.decorators.language import LanguageStart
from MADARAMUSIC.utils.formatters import get_readable_time

from MADARAMUSIC.utils.inline import (
    help_pannel,
    private_panel,
    start_panel,
)

from config import BANNED_USERS
from strings import get_string


# ==============================================
# VOIDRYN MUSIC CONFIGURATION
# ==============================================

welcome_db = db.welcome_config

DEFAULT_IMAGE = "https://files.catbox.moe/aqzdyz.jpg"

START_IMAGES = config.START_IMG_URLS or [DEFAULT_IMAGE]

GREET = [
    "💚",
    "⚡",
    "🔥",
    "🎵",
    "🎶",
    "✨",
]


# ==============================================
# HELPER FUNCTIONS
# ==============================================

def get_start_image():
    images = START_IMAGES

    if isinstance(images, str):
        images = [images] if images else []

    return random.choice(images) if images else DEFAULT_IMAGE


def safe_format(text, **kwargs):
    """Safely replace welcome message placeholders."""

    if not isinstance(text, str):
        return ""

    for key, value in kwargs.items():
        text = text.replace(
            "{" + key + "}",
            str(value),
        )

    return text


async def get_welcome_caption(
    msg_type,
    default_text,
    user,
    bot,
    chat=None,
):

    data = await welcome_db.find_one(
        {"_id": msg_type}
    )

    if data and data.get("message"):
        text = data["message"]
    else:
        text = default_text

    user_name = (
        user.first_name
        if user and user.first_name
        else "User"
    )

    values = {
        "name": user_name,
        "mention": user.mention if user else "User",
        "username": (
            f"@{user.username}"
            if user and user.username
            else "No Username"
        ),
        "bot_name": bot.first_name,
        "chat_name": (
            chat.title if chat else "Private Chat"
        ),
    }

    return safe_format(text, **values)


def get_upload_date(upload_date):

    if not upload_date or len(upload_date) != 8:
        return "Unknown"

    try:
        year = upload_date[:4]
        month = int(upload_date[4:6])
        day = upload_date[6:]

        months = [
            "Jan", "Feb", "Mar", "Apr",
            "May", "Jun", "Jul", "Aug",
            "Sep", "Oct", "Nov", "Dec",
        ]

        if not 1 <= month <= 12:
            return "Unknown"

        return f"{day} {months[month - 1]} {year}"

    except (ValueError, IndexError):
        return "Unknown"


def format_views(views_count):

    if views_count >= 1_000_000_000:
        return f"{views_count / 1_000_000_000:.1f}B views"

    if views_count >= 1_000_000:
        return f"{views_count / 1_000_000:.1f}M views"

    if views_count >= 1_000:
        return f"{views_count / 1_000:.1f}K views"

    return (
        f"{views_count} views"
        if views_count
        else "Unknown Views"
    )


def format_duration(seconds):

    hh, rem = divmod(seconds, 3600)
    mm, ss = divmod(rem, 60)

    return (
        f"{hh}:{mm:02d}:{ss:02d}"
        if hh
        else f"{mm}:{ss:02d}"
    )


# ==============================================
# CUSTOM WELCOME COMMANDS
# ==============================================

@app.on_message(
    filters.command(
        ["setwelcome_dm", "setwelcome_grp"]
    )
    & filters.user(config.OWNER_ID)
)
async def set_welcome_msg(client, message: Message):

    cmd = message.command[0].lower()

    msg_type = (
        "welcome_dm"
        if "dm" in cmd
        else "welcome_group"
    )

    if (
        len(message.command) < 2
        and not message.reply_to_message
    ):

        return await message.reply_text(
            f"❌ <b>Usage:</b>\n"
            f"<code>/{cmd} [Your HTML Message]</code>\n\n"
            "<b>Variables:</b>\n"
            "<code>{name}</code> - First Name\n"
            "<code>{mention}</code> - User Link\n"
            "<code>{username}</code> - Username\n"
            "<code>{bot_name}</code> - Bot Name\n"
            "<code>{chat_name}</code> - Chat Name"
        )

    try:

        if message.reply_to_message:

            replied = message.reply_to_message

            new_msg = (
                replied.text.html
                if replied.text
                else replied.caption.html
                if replied.caption
                else None
            )

        else:

            new_msg = message.text.html.split(
                None,
                1,
            )[1]

        if not new_msg:
            return await message.reply_text(
                "❌ Please provide a text message."
            )

    except (IndexError, AttributeError):

        return await message.reply_text(
            "❌ Text extract nahi kar paya. Dobara try karein."
        )

    await welcome_db.update_one(
        {"_id": msg_type},
        {
            "$set": {
                "message": new_msg,
            }
        },
        upsert=True,
    )

    await message.reply_text(
        f"✅ <b>{msg_type.replace('_', ' ').upper()} "
        "message has been set!</b>"
    )


# ==============================================
# RESET WELCOME MESSAGE
# ==============================================

@app.on_message(
    filters.command(["resetwelcome"])
    & filters.user(config.OWNER_ID)
)
async def reset_welcome_msg(client, message: Message):

    msg_type = "welcome_dm"

    if (
        len(message.command) > 1
        and message.command[1].lower() in ("grp", "group")
    ):
        msg_type = "welcome_group"

    result = await welcome_db.delete_one(
        {"_id": msg_type}
    )

    if result.deleted_count:

        await message.reply_text(
            f"✅ <b>{msg_type.replace('_', ' ').upper()} reset!</b>\n"
            "<i>Default VOIDRYN welcome message restored.</i>"
        )

    else:

        await message.reply_text(
            f"ℹ️ <b>No custom {msg_type.replace('_', ' ')} "
            "was saved.</b>"
        )


# ==============================================
# START COMMAND — PRIVATE
# ==============================================

@app.on_message(
    filters.command(["start"])
    & filters.private
    & ~BANNED_USERS
)
@LanguageStart
async def start_pm(
    client,
    message: Message,
    _,
):

    if not message.from_user:
        return

    try:
        await message.react(emoji="💚")
    except Exception:
        pass

    try:

        emoji_splash = await message.reply_text(
            "🎵  🎶"
        )

        await asyncio.sleep(0.4)
        await emoji_splash.delete()

        loading = await message.reply_text(
            random.choice(GREET)
        )

        await add_served_user(
            message.from_user.id
        )

        animation = [
            "<b>ᴡᴇʟᴄᴏᴍᴇ...</b>",
            "<b>VOIDRYN</b>",
            "<b>VOIDRYN MUSIC 🎵</b>",
            "<b>ᴘʀᴇᴘᴀʀɪɴɢ ʏᴏᴜʀ ᴍᴜsɪᴄ...</b>",
            "<b>READY! 💚</b>",
        ]

        for frame in animation:

            await asyncio.sleep(0.15)

            await loading.edit_text(frame)

        await loading.delete()

    except Exception:
        pass

    # ------------------------------------------
    # START PAYLOADS
    # ------------------------------------------

    if len(message.text.split()) > 1:

        name = message.text.split(
            None,
            1,
        )[1]

        if name.startswith("help"):

            keyboard = help_pannel(_)

            return await message.reply_photo(
                get_start_image(),
                caption=_["help_1"].format(
                    config.SUPPORT_CHAT
                ),
                reply_markup=keyboard,
            )

        elif name.startswith("sud"):

            return await sudoers_list(
                client=client,
                message=message,
                _=_,
            )

        elif name.startswith("inf"):

            m = await message.reply_text("🔎")

            try:

                query = name

                for prefix in (
                    "info_",
                    "inf_",
                    "inf",
                ):

                    if query.startswith(prefix):
                        query = query[len(prefix):]
                        break

                if not query:
                    raise ValueError(
                        "Missing YouTube video ID."
                    )

                video_url = (
                    f"https://www.youtube.com/watch?v={query}"
                )

                def fetch_info():

                    options = {
                        "quiet": True,
                        "no_warnings": True,
                        "skip_download": True,
                        "noplaylist": True,
                    }

                    with yt_dlp.YoutubeDL(options) as ydl:

                        return (
                            ydl.extract_info(
                                video_url,
                                download=False,
                            )
                            or {}
                        )

                loop = asyncio.get_running_loop()

                info = await loop.run_in_executor(
                    None,
                    fetch_info,
                )

                title = (
                    info.get("title")
                    or "Unknown"
                )

                duration_seconds = int(
                    info.get("duration") or 0
                )

                duration = format_duration(
                    duration_seconds
                )

                views_count = int(
                    info.get("view_count") or 0
                )

                views = format_views(
                    views_count
                )

                channel_link = (
                    info.get("channel_url")
                    or info.get("uploader_url")
                    or ""
                )

                channel = (
                    info.get("uploader")
                    or info.get("channel")
                    or "Unknown"
                )

                published = get_upload_date(
                    info.get("upload_date")
                )

                searched_text = _["start_6"].format(
                    title,
                    duration,
                    views,
                    published,
                    channel_link,
                    channel,
                    app.mention,
                )

                keyboard = InlineKeyboardMarkup(
                    [
                        [
                            InlineKeyboardButton(
                                text=_["S_B_8"],
                                url=video_url,
                            ),
                            InlineKeyboardButton(
                                text=_["S_B_9"],
                                url=config.SUPPORT_CHAT,
                            ),
                        ]
                    ]
                )

                thumbnail = info.get("thumbnail")

                await m.delete()

                if thumbnail:

                    await app.send_photo(
                        chat_id=message.chat.id,
                        photo=thumbnail,
                        caption=searched_text,
                        reply_markup=keyboard,
                    )

                else:

                    await app.send_message(
                        chat_id=message.chat.id,
                        text=searched_text,
                        reply_markup=keyboard,
                    )

            except Exception as error:

                try:
                    await m.edit_text(
                        "❌ Could not fetch video information.\n"
                        f"<code>{type(error).__name__}</code>"
                    )
                except Exception:
                    pass

            return

    # ------------------------------------------
    # NORMAL PRIVATE START
    # ------------------------------------------

    out = private_panel(_)

    served_chats = len(
        await get_served_chats()
    )

    served_users = len(
        await get_served_users()
    )

    UP, CPU, RAM, DISK = await bot_sys_stats()

    default_caption = _["start_2"].format(
        message.from_user.mention,
        app.mention,
        UP,
        DISK,
        CPU,
        RAM,
        served_users,
        served_chats,
    )

    final_caption = await get_welcome_caption(
        "welcome_dm",
        default_caption,
        message.from_user,
        await client.get_me(),
    )

    await message.reply_photo(
        get_start_image(),
        has_spoiler=True,
        caption=final_caption,
        reply_markup=InlineKeyboardMarkup(out),
    )

    # ------------------------------------------
    # LOGGER NOTIFICATION
    # ------------------------------------------

    if await is_on_off(2):

        username = (
            f"@{message.from_user.username}"
            if message.from_user.username
            else "No Username"
        )

        try:

            await app.send_message(
                chat_id=config.LOGGER_ID,
                text=(
                    f"❖ {message.from_user.mention} "
                    "ᴊᴜsᴛ sᴛᴀʀᴛᴇᴅ ᴛʜᴇ ʙᴏᴛ.\n\n"
                    f"<b>๏ ᴜsᴇʀ ɪᴅ :</b> "
                    f"<code>{message.from_user.id}</code>\n"
                    f"<b>๏ ᴜsᴇʀɴᴀᴍᴇ :</b> {username}"
                ),
            )

        except Exception:
            pass


# ==============================================
# START COMMAND — GROUP
# ==============================================

@app.on_message(
    filters.command(["start"])
    & filters.group
    & ~BANNED_USERS
)
@LanguageStart
async def start_gp(
    client,
    message: Message,
    _,
):

    out = start_panel(_)

    uptime = int(
        time.time() - _boot_
    )

    default_caption = _["start_1"].format(
        app.mention,
        get_readable_time(uptime),
    )

    final_caption = await get_welcome_caption(
        "welcome_group",
        default_caption,
        message.from_user,
        await client.get_me(),
        message.chat,
    )

    await message.reply_photo(
        get_start_image(),
        caption=final_caption,
        reply_markup=InlineKeyboardMarkup(out),
    )

    await add_served_chat(
        message.chat.id
    )


# ==============================================
# NEW MEMBER WELCOME
# ==============================================

@app.on_message(
    filters.new_chat_members,
    group=-1,
)
async def welcome(
    client,
    message: Message,
):

    for member in message.new_chat_members:

        try:

            language = await get_lang(
                message.chat.id
            )

            _ = get_string(language)

            # ----------------------------------
            # BANNED USER CHECK
            # ----------------------------------

            if await is_banned_user(member.id):

                try:
                    await message.chat.ban_member(
                        member.id
                    )
                except Exception:
                    pass

            # ----------------------------------
            # BOT ADDED TO GROUP
            # ----------------------------------

            if member.id == app.id:

                if message.chat.type != ChatType.SUPERGROUP:

                    await message.reply_text(
                        _["start_4"]
                    )

                    return await app.leave_chat(
                        message.chat.id
                    )

                if message.chat.id in await blacklisted_chats():

                    await message.reply_text(
                        _["start_5"].format(
                            app.mention,
                            (
                                f"https://t.me/{app.username}"
                                "?start=sudolist"
                            ),
                            config.SUPPORT_CHAT,
                        ),
                        disable_web_page_preview=True,
                    )

                    return await app.leave_chat(
                        message.chat.id
                    )

                out = start_panel(_)

                default_caption = _["start_3"].format(
                    (
                        message.from_user.mention
                        if message.from_user
                        else "Group Admin"
                    ),
                    app.mention,
                    message.chat.title,
                    app.mention,
                )

                final_caption = await get_welcome_caption(
                    "welcome_group",
                    default_caption,
                    member,
                    await client.get_me(),
                    message.chat,
                )

                await message.reply_photo(
                    get_start_image(),
                    has_spoiler=True,
                    caption=final_caption,
                    reply_markup=InlineKeyboardMarkup(out),
                )

                await add_served_chat(
                    message.chat.id
                )

                await message.stop_propagation()

        except Exception as ex:

            print(
                f"VOIDRYN MUSIC welcome error: {ex}"
            )


# ==============================================
# END OF VOIDRYN START SYSTEM
# ==============================================
