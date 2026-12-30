# -----------------------------------------------
# 🔸 VOIDRYN MUSIC — SETTINGS
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio
from time import time

from pyrogram import filters
from pyrogram.enums import ChatType
from pyrogram.errors import MessageNotModified
from pyrogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

from MADARAMUSIC import app

from MADARAMUSIC.utils.database import (
    add_nonadmin_chat,
    get_authuser,
    get_authuser_names,
    get_playmode,
    get_playtype,
    get_upvote_count,
    is_nonadmin_chat,
    is_skipmode,
    remove_nonadmin_chat,
    set_playmode,
    set_playtype,
    set_upvotes,
    skip_off,
    skip_on,
)

from MADARAMUSIC.utils.decorators.admins import ActualAdminCB
from MADARAMUSIC.utils.decorators.language import (
    language,
    languageCB,
)

from MADARAMUSIC.utils.inline.settings import (
    auth_users_markup,
    playmode_users_markup,
    setting_markup,
    vote_mode_markup,
)

from MADARAMUSIC.utils.inline.start import private_panel

from config import BANNED_USERS, OWNER_ID
import config


# -----------------------------------------------
# HELPER FUNCTIONS
# -----------------------------------------------

def get_chat_id(callback):
    if not callback.message:
        return None
    return callback.message.chat.id


async def edit_settings_markup(callback, buttons):
    try:
        return await callback.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    except MessageNotModified:
        return None


# -----------------------------------------------
# SETTINGS COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(["settings", "setting"])
    & filters.group
    & ~BANNED_USERS
)
@language
async def settings_mar(client, message: Message, _):

    buttons = setting_markup(_)

    await message.reply_text(
        _["setting_1"].format(
            app.mention,
            message.chat.id,
            message.chat.title,
        ),
        reply_markup=InlineKeyboardMarkup(buttons),
    )


# -----------------------------------------------
# SETTINGS CALLBACK
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^settings_helper$")
    & ~BANNED_USERS
)
@languageCB
async def settings_cb(client, CallbackQuery, _):

    try:
        await CallbackQuery.answer(_["set_cb_5"])
    except Exception:
        pass

    buttons = setting_markup(_)

    return await CallbackQuery.edit_message_text(
        _["setting_1"].format(
            app.mention,
            CallbackQuery.message.chat.id,
            CallbackQuery.message.chat.title,
        ),
        reply_markup=InlineKeyboardMarkup(buttons),
    )


# -----------------------------------------------
# SETTINGS BACK BUTTON
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^settingsback_helper$")
    & ~BANNED_USERS
)
@languageCB
async def settings_back_markup(
    client,
    CallbackQuery: CallbackQuery,
    _,
):

    try:
        await CallbackQuery.answer()
    except Exception:
        pass

    if CallbackQuery.message.chat.type == ChatType.PRIVATE:

        try:
            await app.resolve_peer(OWNER_ID)
        except Exception:
            pass

        buttons = private_panel(_)

        return await CallbackQuery.edit_message_text(
            _["start_2"].format(
                CallbackQuery.from_user.mention,
                app.mention,
            ),
            reply_markup=InlineKeyboardMarkup(buttons),
        )

    buttons = setting_markup(_)

    return await CallbackQuery.edit_message_reply_markup(
        reply_markup=InlineKeyboardMarkup(buttons)
    )


# -----------------------------------------------
# SUPPORT / ABOUT SECTION
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^shiv_Shashank$")
    & ~BANNED_USERS
)
@languageCB
async def support(client, CallbackQuery, _):

    await CallbackQuery.edit_message_text(
        _["ABOUT_1"].format(app.mention),
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        text="ʙᴏᴛ-ᴀᴘɪ-ɪɴғᴏ 💌",
                        callback_data="api_status",
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="sᴜᴘᴘᴏʀᴛ",
                        url=config.SUPPORT_CHAT,
                    ),
                    InlineKeyboardButton(
                        text="ᴜᴘᴅᴀᴛᴇs",
                        url=config.SUPPORT_CHANNEL,
                    ),
                ],
                [
                    InlineKeyboardButton(
                        text="ʙᴀᴄᴋ",
                        callback_data="settingsback_helper",
                    )
                ],
            ]
        ),
    )


# -----------------------------------------------
# BOT RESPONSE STATUS
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^api_status$")
    & ~BANNED_USERS
)
async def show_bot_info(client, q: CallbackQuery):

    start = time()
    await asyncio.sleep(0.1)

    delta_ping = (time() - start) * 1000

    txt = (
        "💌 <b>VOIDRYN MUSIC STATUS</b>\n\n"
        f"• ʙᴏᴛ: ʀᴜɴɴɪɴɢ\n"
        f"• ᴘʀᴏᴊᴇᴄᴛ: ᴠᴏɪᴅʀʏɴ ᴍᴜsɪᴄ\n"
        f"• ʀᴇsᴘᴏɴsᴇ ᴅᴇʟᴀʏ: {delta_ping:.2f} ms\n\n"
        "ᴛʜɪs ɪs ᴛʜᴇ ʙᴏᴛ ʀᴇsᴘᴏɴsᴇ ᴅᴇʟᴀʏ."
    )

    await q.answer(
        txt,
        show_alert=True,
    )


# -----------------------------------------------
# SETTINGS WITHOUT ADMIN RIGHTS
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(
        pattern=(
            r"^(SEARCHANSWER|PLAYMODEANSWER|PLAYTYPEANSWER|"
            r"AUTHANSWER|ANSWERVOMODE|VOTEANSWER|PM|AU|VM)$"
        )
    )
    & ~BANNED_USERS
)
@languageCB
async def without_Admin_rights(client, CallbackQuery, _):

    command = CallbackQuery.matches[0].group(1)
    chat_id = get_chat_id(CallbackQuery)

    if not chat_id:
        return

    alerts = {
        "SEARCHANSWER": "setting_2",
        "PLAYMODEANSWER": "setting_5",
        "PLAYTYPEANSWER": "setting_6",
        "AUTHANSWER": "setting_3",
        "VOTEANSWER": "setting_8",
    }

    if command in alerts:

        return await CallbackQuery.answer(
            _[alerts[command]],
            show_alert=True,
        )

    if command == "ANSWERVOMODE":

        current = await get_upvote_count(chat_id)

        return await CallbackQuery.answer(
            _["setting_9"].format(current),
            show_alert=True,
        )

    if command == "PM":

        try:
            await CallbackQuery.answer(
                _["set_cb_2"],
                show_alert=True,
            )
        except Exception:
            pass

        playmode = await get_playmode(chat_id)

        Direct = playmode == "Direct"

        is_non_admin = await is_nonadmin_chat(chat_id)
        Group = True if not is_non_admin else None

        playty = await get_playtype(chat_id)
        Playtype = True if playty != "Everyone" else None

        buttons = playmode_users_markup(
            _,
            Direct,
            Group,
            Playtype,
        )

    elif command == "AU":

        try:
            await CallbackQuery.answer(
                _["set_cb_1"],
                show_alert=True,
            )
        except Exception:
            pass

        is_non_admin = await is_nonadmin_chat(chat_id)

        buttons = (
            auth_users_markup(_, True)
            if not is_non_admin
            else auth_users_markup(_)
        )

    elif command == "VM":

        mode = await is_skipmode(chat_id)
        current = await get_upvote_count(chat_id)

        buttons = vote_mode_markup(
            _,
            current,
            mode,
        )

    else:
        return

    try:
        return await CallbackQuery.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    except MessageNotModified:
        return


# -----------------------------------------------
# UPVOTE COUNT CHANGE
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^FERRARIUDTI")
    & ~BANNED_USERS
)
@ActualAdminCB
async def addition(client, CallbackQuery, _):

    parts = CallbackQuery.data.strip().split(maxsplit=1)

    if len(parts) < 2:
        return await CallbackQuery.answer(
            "Invalid setting.",
            show_alert=True,
        )

    mode = parts[1].strip()
    chat_id = get_chat_id(CallbackQuery)

    if not chat_id:
        return

    if mode not in ("M", "P"):
        return await CallbackQuery.answer(
            "Invalid upvote option.",
            show_alert=True,
        )

    if not await is_skipmode(chat_id):

        return await CallbackQuery.answer(
            _["setting_10"],
            show_alert=True,
        )

    current = await get_upvote_count(chat_id)

    if mode == "M":

        final = current - 2

        if final < 2:
            return await CallbackQuery.answer(
                _["setting_11"],
                show_alert=True,
            )

        final = max(2, final)

    else:

        final = current + 2

        if final > 15:
            return await CallbackQuery.answer(
                _["setting_12"],
                show_alert=True,
            )

        final = min(15, final)

    await set_upvotes(chat_id, final)

    buttons = vote_mode_markup(
        _,
        final,
        True,
    )

    try:
        return await CallbackQuery.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    except MessageNotModified:
        return


# -----------------------------------------------
# PLAY MODE / CHANNEL MODE / PLAY TYPE
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(
        pattern=r"^(MODECHANGE|CHANNELMODECHANGE|PLAYTYPECHANGE)$"
    )
    & ~BANNED_USERS
)
@ActualAdminCB
async def playmode_ans(client, CallbackQuery, _):

    command = CallbackQuery.matches[0].group(1)
    chat_id = get_chat_id(CallbackQuery)

    if not chat_id:
        return

    if command == "CHANNELMODECHANGE":

        is_non_admin = await is_nonadmin_chat(chat_id)

        if not is_non_admin:
            await add_nonadmin_chat(chat_id)
        else:
            await remove_nonadmin_chat(chat_id)

        playmode = await get_playmode(chat_id)
        Direct = playmode == "Direct"

        is_non_admin = await is_nonadmin_chat(chat_id)
        Group = True if not is_non_admin else None

        playty = await get_playtype(chat_id)
        Playtype = True if playty != "Everyone" else None

        buttons = playmode_users_markup(
            _,
            Direct,
            Group,
            Playtype,
        )

    elif command == "MODECHANGE":

        try:
            await CallbackQuery.answer(
                _["set_cb_3"],
                show_alert=True,
            )
        except Exception:
            pass

        playmode = await get_playmode(chat_id)

        if playmode == "Direct":
            await set_playmode(chat_id, "Inline")
            Direct = None
        else:
            await set_playmode(chat_id, "Direct")
            Direct = True

        is_non_admin = await is_nonadmin_chat(chat_id)
        Group = True if not is_non_admin else None

        playty = await get_playtype(chat_id)
        Playtype = False if playty == "Everyone" else True

        buttons = playmode_users_markup(
            _,
            Direct,
            Group,
            Playtype,
        )

    elif command == "PLAYTYPECHANGE":

        try:
            await CallbackQuery.answer(
                _["set_cb_3"],
                show_alert=True,
            )
        except Exception:
            pass

        playty = await get_playtype(chat_id)

        if playty == "Everyone":
            await set_playtype(chat_id, "Admin")
            Playtype = False
        else:
            await set_playtype(chat_id, "Everyone")
            Playtype = True

        playmode = await get_playmode(chat_id)
        Direct = playmode == "Direct"

        is_non_admin = await is_nonadmin_chat(chat_id)
        Group = True if not is_non_admin else None

        buttons = playmode_users_markup(
            _,
            Direct,
            Group,
            Playtype,
        )

    else:
        return

    try:
        return await CallbackQuery.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    except MessageNotModified:
        return


# -----------------------------------------------
# AUTH USERS SETTINGS
# -----------------------------------------------

@app.on_callback_query(
    filters.regex(pattern=r"^(AUTH|AUTHLIST)$")
    & ~BANNED_USERS
)
@ActualAdminCB
async def authusers_mar(client, CallbackQuery, _):

    command = CallbackQuery.matches[0].group(1)
    chat_id = get_chat_id(CallbackQuery)

    if not chat_id:
        return

    if command == "AUTHLIST":

        authusers = await get_authuser_names(chat_id)

        if not authusers:
            return await CallbackQuery.answer(
                _["setting_4"],
                show_alert=True,
            )

        try:
            await CallbackQuery.answer(
                _["set_cb_4"],
                show_alert=True,
            )
        except Exception:
            pass

        j = 0

        await CallbackQuery.edit_message_text(
            _["auth_6"]
        )

        msg = _["auth_7"].format(
            CallbackQuery.message.chat.title
        )

        for note in authusers:

            user_data = await get_authuser(
                chat_id,
                note,
            )

            if not user_data:
                continue

            user_id = user_data.get("auth_user_id")
            admin_id = user_data.get("admin_id")
            admin_name = user_data.get("admin_name", "Unknown")

            if not user_id:
                continue

            try:
                user = await app.get_users(user_id)
                user_name = user.first_name
            except Exception:
                continue

            j += 1

            msg += (
                f"{j}➤ {user_name}"
                f"[<code>{user_id}</code>]\n"
            )

            msg += (
                f"   {_['auth_8']} "
                f"{admin_name}"
                f"[<code>{admin_id}</code>]\n\n"
            )

        buttons = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        text=_["BACK_BUTTON"],
                        callback_data="AU",
                    ),
                    InlineKeyboardButton(
                        text=_["CLOSE_BUTTON"],
                        callback_data="close",
                    ),
                ]
            ]
        )

        try:
            return await CallbackQuery.edit_message_text(
                msg,
                reply_markup=buttons,
            )
        except MessageNotModified:
            return

    try:
        await CallbackQuery.answer(
            _["set_cb_3"],
            show_alert=True,
        )
    except Exception:
        pass

    if command == "AUTH":

        is_non_admin = await is_nonadmin_chat(chat_id)

        if not is_non_admin:
            await add_nonadmin_chat(chat_id)
            buttons = auth_users_markup(_)
        else:
            await remove_nonadmin_chat(chat_id)
            buttons = auth_users_markup(_, True)

    else:
        return

    try:
        return await CallbackQuery.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    except MessageNotModified:
        return


# -----------------------------------------------
# VOTE MODE ON / OFF
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^VOMODECHANGE$")
    & ~BANNED_USERS
)
@ActualAdminCB
async def vote_change(client, CallbackQuery, _):

    chat_id = get_chat_id(CallbackQuery)

    if not chat_id:
        return

    try:
        await CallbackQuery.answer(
            _["set_cb_3"],
            show_alert=True,
        )
    except Exception:
        pass

    if await is_skipmode(chat_id):
        await skip_off(chat_id)
        mode = None
    else:
        await skip_on(chat_id)
        mode = True

    current = await get_upvote_count(chat_id)

    buttons = vote_mode_markup(
        _,
        current,
        mode,
    )

    try:
        return await CallbackQuery.edit_message_reply_markup(
            reply_markup=InlineKeyboardMarkup(buttons)
        )
    except MessageNotModified:
        return


# -----------------------------------------------
# END OF VOIDRYN MUSIC SETTINGS
# -----------------------------------------------
