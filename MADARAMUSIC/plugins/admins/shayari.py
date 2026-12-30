# -----------------------------------------------
# 🔸 VOIDRYN MUSIC
# 🔹 Developed & Owned by: VOIDRYN
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import asyncio
import random

from pyrogram import filters
from pyrogram.enums import ChatType, ChatMemberStatus

from MADARAMUSIC import app


# -----------------------------------------------
# SETTINGS
# -----------------------------------------------

spam_chats = set()

MAX_TAGS = 10
SEND_DELAY = 4


# -----------------------------------------------
# EMOJI COLLECTION
# -----------------------------------------------

EMOJI = [
    "🦋🌸💐🌷",
    "🥀🌹🌺🌻",
    "❤️💚💙💜",
    "🌸🌿🍀🌼",
    "✨💫⭐🌟",
    "🧚🌸🦋💖",
    "🌙⭐🌌✨",
    "🎀💝💗💕",
    "🍁🌾🌿🌷",
    "🕊️🦋🌸💐",
]


# -----------------------------------------------
# SHAYARI COLLECTION
# -----------------------------------------------

SHAYRI = [

    "🌺 **कुछ रिश्ते शब्दों के मोहताज नहीं होते, "
    "कुछ लोग दिल के बहुत खास होते हैं।** 🌺\n\n"
    "🥀 Kuch rishte lafzon ke mohtaj nahi hote, "
    "kuch log dil ke bahut khaas hote hain. 🥀",

    "🌺 **मुस्कुराने की वजह बन जाते हैं कुछ लोग, "
    "जिनसे मिलकर अपने से लगने लगते हैं लोग।** 🌺\n\n"
    "🥀 Muskurane ki wajah ban jaate hain kuch log. 🥀",

    "🌺 **खामोशी भी बहुत कुछ कह जाती है, "
    "जब समझने वाला कोई अपना मिल जाता है।** 🌺\n\n"
    "🥀 Khamoshi bhi bahut kuch keh jaati hai. 🥀",

    "🌺 **चाँद की रोशनी और तारों का साथ हो, "
    "हर दिन आपके चेहरे पर मुस्कान हो।** 🌺\n\n"
    "🥀 Chand ki roshni aur taaron ka saath ho. 🥀",

    "🌺 **कुछ सपने आँखों में सजाए रखना, "
    "मुश्किल वक्त में भी मुस्कुराए रखना।** 🌺\n\n"
    "🥀 Kuch sapne aankhon mein sajaye rakhna. 🥀",

    "🌺 **दिल की किताब में एक नाम खास है, "
    "दूर होकर भी जो हमेशा मेरे पास है।** 🌺\n\n"
    "🥀 Dil ki kitaab mein ek naam khaas hai. 🥀",

    "🌺 **हर शाम खूबसूरत हो जरूरी तो नहीं, "
    "हर मुलाकात मुकम्मल हो जरूरी तो नहीं।** 🌺\n\n"
    "🥀 Har shaam khoobsurat ho zaroori toh nahi. 🥀",

    "🌺 **वक्त बदलता है, हालात बदल जाते हैं, "
    "पर सच्चे रिश्ते कहाँ बदल पाते हैं।** 🌺\n\n"
    "🥀 Waqt badalta hai, sachhe rishte nahi. 🥀",

    "🌺 **फूलों जैसी खुशबू बनी रहे जिंदगी में, "
    "खुशियों की रोशनी रहे हर घड़ी में।** 🌺\n\n"
    "🥀 Phoolon jaisi khushboo bani rahe zindagi mein. 🥀",

    "🌺 **ना दौलत की चाह, ना शोहरत का अरमान, "
    "बस अपनों के चेहरे पर रहे मुस्कान।** 🌺\n\n"
    "🥀 Bas apno ke chehre par rahe muskaan. 🥀",

    "🌺 **कभी हँसी तो कभी याद बन जाते हो, "
    "तुम हर पल एक खूबसूरत एहसास बन जाते हो।** 🌺\n\n"
    "🥀 Tum har pal ek khoobsurat ehsaas ban jaate ho. 🥀",

    "🌺 **मंजिल उन्हीं को मिलती है जिनके सपनों में जान होती है, "
    "पंखों से कुछ नहीं होता हौसलों से उड़ान होती है।** 🌺\n\n"
    "🥀 Hauslon se hi udaan hoti hai. 🥀",

    "🌺 **तेरी हँसी से रोशन मेरी हर शाम रहे, "
    "खुशियों से भरा तेरा हर एक मुकाम रहे।** 🌺\n\n"
    "🥀 Teri hasi se roshan meri har shaam rahe. 🥀",

    "🌺 **कुछ पल यादगार बन जाते हैं, "
    "कुछ लोग दिल के करीब आ जाते हैं।** 🌺\n\n"
    "🥀 Kuch pal yaadgaar ban jaate hain. 🥀",

    "🌺 **जिंदगी छोटी है इसे मुस्कुराकर बिताना, "
    "हर मिलने वाले के दिल में अच्छी याद बनाना।** 🌺\n\n"
    "🥀 Zindagi ko muskura kar bitana. 🥀",

]


# -----------------------------------------------
# ADMIN CHECK
# -----------------------------------------------

async def check_admin(client, message):

    if not message.from_user:
        return False

    try:
        member = await client.get_chat_member(
            message.chat.id,
            message.from_user.id,
        )

        return member.status in (
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.OWNER,
        )

    except Exception:
        return False


# -----------------------------------------------
# SHAYARI COMMAND
# -----------------------------------------------

@app.on_message(
    filters.command(
        ["shayari"],
        prefixes=["/", "@", "#"],
    )
)
async def mentionall(client, message):

    chat_id = message.chat.id

    if message.chat.type == ChatType.PRIVATE:
        return await message.reply_text(
            "⚠️ This command is only for groups."
        )

    if not await check_admin(client, message):
        return await message.reply_text(
            "🚫 Only group admins can use this command."
        )

    if message.reply_to_message:
        mode = "reply"
        target = message.reply_to_message

    elif message.text and len(message.command) > 1:
        mode = "text"
        target = message.text.split(None, 1)[1].strip()

    else:
        return await message.reply_text(
            "👑 Usage:\n"
            "/shayari your text\n\n"
            "Or reply to a message with /shayari."
        )

    if chat_id in spam_chats:
        return await message.reply_text(
            "⚠️ A Shayari process is already running."
        )

    spam_chats.add(chat_id)
    count = 0

    try:

        async for member in client.get_chat_members(chat_id):

            if chat_id not in spam_chats:
                break

            user = member.user

            if user.is_bot:
                continue

            if count >= MAX_TAGS:
                break

            if mode == "text":

                text = (
                    f"[{user.first_name}]"
                    f"(tg://user?id={user.id})\n\n"
                    f"{random.choice(SHAYRI)}"
                )

                await client.send_message(
                    chat_id,
                    text,
                )

            else:

                emoji = random.choice(EMOJI)

                await target.reply_text(
                    f"[{emoji}](tg://user?id={user.id})"
                )

            count += 1

            await asyncio.sleep(SEND_DELAY)

        if chat_id in spam_chats:

            await message.reply_text(
                f"✅ Shayari process completed!\n"
                f"Members tagged: {count}"
            )

        else:

            await message.reply_text(
                f"⚠️ Shayari process stopped!\n"
                f"Members tagged: {count}"
            )

    except Exception as error:

        await message.reply_text(
            f"❌ Shayari error: {error}"
        )

    finally:

        spam_chats.discard(chat_id)


# -----------------------------------------------
# STOP COMMANDS
# -----------------------------------------------

@app.on_message(
    filters.command(["shstop", "shayarioff"])
)
async def cancel_spam(client, message):

    chat_id = message.chat.id

    if not await check_admin(client, message):
        return await message.reply_text(
            "🚫 Only group admins can stop this process."
        )

    if chat_id not in spam_chats:
        return await message.reply_text(
            "⚠️ Currently no Shayari process is running."
        )

    spam_chats.discard(chat_id)

    return await message.reply_text(
        "✅ 🌟 Shayari process stopped!"
    )


# -----------------------------------------------
# END OF VOIDRYN SHAYARI
# ----------------------------------------------- 
