# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import random
from typing import Union

from pyrogram import filters, types, enums
from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    Message,
)

from MADARAMUSIC import app
from MADARAMUSIC.utils import help_pannel
from MADARAMUSIC.utils.database import get_lang
from MADARAMUSIC.utils.decorators.language import (
    LanguageStart,
    languageCB,
)
from MADARAMUSIC.utils.inline.help import (
    help_back_markup,
    private_help_panel,
)

from config import (
    BANNED_USERS,
    START_IMG_URL,
    START_IMG_URLS,
    SUPPORT_CHAT,
)

from strings import get_string, helpers
from MADARAMUSIC.utils.stuffs.buttons import BUTTONS
from MADARAMUSIC.utils.stuffs.helper import Helper


# -----------------------------------------------
# MESSAGE EFFECTS
# -----------------------------------------------

EFFECT_IDS = [
    5046509860389126442,
    5107584321108051014,
    5104841245755180586,
    5159385139981059251,
]


# -----------------------------------------------
# HELPER FUNCTIONS
# -----------------------------------------------

def get_start_image():
    images = START_IMG_URLS or (
        [START_IMG_URL] if START_IMG_URL else []
    )

    return random.choice(images) if images else None


def get_callback_value(data):
    parts = data.strip().split(maxsplit=1)
    return parts[1] if len(parts) > 1 else ""


# -----------------------------------------------
# PRIVATE HELP COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(["help"])
    & filters.private
    & ~BANNED_USERS
)
@app.on_callback_query(
    filters.regex("^settings_back_helper$")
    & ~BANNED_USERS
)
async def helper_private(
    client,
    update: Union[types.Message, types.CallbackQuery],
):

    is_callback = isinstance(
        update,
        types.CallbackQuery,
    )

    if is_callback:

        try:
            await update.answer()
        except Exception:
            pass

        chat_id = update.message.chat.id

        language = await get_lang(chat_id)
        _ = get_string(language)

        keyboard = help_pannel(_, True)

        await update.edit_message_text(
            _["help_1"].format(SUPPORT_CHAT),
            reply_markup=keyboard,
        )

    else:

        try:
            await update.delete()
        except Exception:
            pass

        language = await get_lang(update.chat.id)
        _ = get_string(language)

        keyboard = help_pannel(_)
        image = get_start_image()

        if image:
            await update.reply_photo(
                photo=image,
                caption=_["help_1"].format(SUPPORT_CHAT),
                reply_markup=keyboard,
                message_effect_id=random.choice(EFFECT_IDS),
            )
        else:
            await update.reply_text(
                _["help_1"].format(SUPPORT_CHAT),
                reply_markup=keyboard,
            )


# -----------------------------------------------
# GROUP HELP COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(["help"])
    & filters.group
    & ~BANNED_USERS
)
@LanguageStart
async def help_com_group(
    client,
    message: Message,
    _,
):

    keyboard = private_help_panel(_)

    await message.reply_text(
        _["help_2"],
        reply_markup=InlineKeyboardMarkup(keyboard),
        message_effect_id=random.choice(EFFECT_IDS),
    )


# -----------------------------------------------
# HELP CALLBACK SECTIONS
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^help_callback")
    & ~BANNED_USERS
)
@languageCB
async def helper_cb(
    client,
    CallbackQuery,
    _,
):

    cb = get_callback_value(CallbackQuery.data)

    keyboard = help_back_markup(_)

    help_sections = {
        "hb1": helpers.HELP_1,
        "hb2": helpers.HELP_2,
        "hb3": helpers.HELP_3,
        "hb4": helpers.HELP_4,
        "hb5": helpers.HELP_5,
        "hb6": helpers.HELP_6,
        "hb7": helpers.HELP_7,
        "hb8": helpers.HELP_8,
        "hb9": helpers.HELP_9,
        "hb10": helpers.HELP_10,
        "hb11": helpers.HELP_11,
        "hb12": helpers.HELP_12,
        "hb13": helpers.HELP_13,
        "hb14": helpers.HELP_14,
        "hb15": helpers.HELP_15,
        "hb16": helpers.HELP_16,
        "hb17": helpers.HELP_17,
        "hb18": helpers.HELP_18,
        "hb19": helpers.HELP_19,
        "hb20": helpers.HELP_20,
        "hb21": helpers.HELP_21,
    }

    text = help_sections.get(cb)

    if not text:
        return await CallbackQuery.answer(
            "Invalid help section.",
            show_alert=True,
        )

    await CallbackQuery.edit_message_text(
        text,
        reply_markup=keyboard,
    )


# -----------------------------------------------
# MORE BOT HELP
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^mbot_cb$")
    & ~BANNED_USERS
)
async def helper_mbot_cb(
    client,
    CallbackQuery,
):

    await CallbackQuery.edit_message_text(
        Helper.HELP_M,
        reply_markup=InlineKeyboardMarkup(
            BUTTONS.MBUTTON
        ),
    )


# -----------------------------------------------
# MANAGE BOT BACK BUTTON
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^managebot123")
)
async def on_back_button(
    client,
    CallbackQuery,
):

    cb = get_callback_value(
        CallbackQuery.data
    )

    if cb != "settings_back_helper":
        return await CallbackQuery.answer(
            "Invalid button.",
            show_alert=True,
        )

    chat_id = CallbackQuery.message.chat.id

    language = await get_lang(chat_id)
    _ = get_string(language)

    keyboard = help_pannel(_, True)

    await CallbackQuery.edit_message_text(
        _["help_1"].format(SUPPORT_CHAT),
        reply_markup=keyboard,
    )


# -----------------------------------------------
# MORE PLUGINS BUTTON
# -----------------------------------------------

@app.on_callback_query(
    filters.regex("^mplus")
)
async def mb_plugin_button(
    client,
    CallbackQuery,
):

    cb = get_callback_value(
        CallbackQuery.data
    )

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "ʙᴀᴄᴋ",
                    callback_data="mbot_cb",
                )
            ]
        ]
    )

    if not cb:
        return await CallbackQuery.answer(
            "Invalid plugin request.",
            show_alert=True,
        )

    if cb == "Okieeeeee":

        await CallbackQuery.edit_message_text(
            "`Something went wrong.`",
            reply_markup=keyboard,
            parse_mode=enums.ParseMode.MARKDOWN,
        )

    elif hasattr(Helper, cb):

        await CallbackQuery.edit_message_text(
            getattr(Helper, cb),
            reply_markup=keyboard,
        )

    else:

        await CallbackQuery.answer(
            "Plugin information not found.",
            show_alert=True,
        )


# -----------------------------------------------
# END OF VOIDRYN HELP
# -----------------------------------------------
