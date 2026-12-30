
# -----------------------------------------------
# VOIDRYN MUSIC BOT
# Customized fork of Hacker X Madara
# Original copyright and LICENSE retained.
# -----------------------------------------------

import re
from os import getenv
from dotenv import load_dotenv
from pyrogram import filters

load_dotenv()

# ─── Required Credentials ──────────────────────
API_ID = int(getenv("API_ID", "0"))
API_HASH = getenv("API_HASH")
BOT_TOKEN = getenv("BOT_TOKEN")

if not API_ID or not API_HASH or not BOT_TOKEN:
    raise SystemExit(
        "\n[ERROR] Missing required secrets!\n"
        "Set API_ID, API_HASH and BOT_TOKEN.\n"
    )

# ─── VOIDRYN Identity ──────────────────────────
OWNER_USERNAME = getenv("OWNER_USERNAME", "YOUR_TELEGRAM_USERNAME")
BOT_USERNAME = getenv("BOT_USERNAME", "YOUR_BOT_USERNAME")
BOT_NAME = getenv("BOT_NAME", "VOIDRYN MUSIC")
ASSUSERNAME = getenv("ASSUSERNAME", "VOIDRYN ASSISTANT")

# ─── Database ──────────────────────────────────
MONGO_DB_URI = getenv("MONGO_DB_URI")

# ─── Limits & IDs ──────────────────────────────
DURATION_LIMIT_MIN = int(getenv("DURATION_LIMIT", "17000"))
LOGGER_ID = int(getenv("LOGGER_ID", getenv("LOG_GROUP_ID", "0")))
OWNER_ID = int(getenv("OWNER_ID", "0"))

# ─── Heroku ────────────────────────────────────
HEROKU_APP_NAME = getenv("HEROKU_APP_NAME")
HEROKU_API_KEY = getenv("HEROKU_API_KEY")

# ─── GitHub ────────────────────────────────────
UPSTREAM_REPO = getenv(
    "UPSTREAM_REPO",
    "https://github.com/voidryn-void/voidryn-music-bot"
)
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "main")
GIT_TOKEN = getenv("GIT_TOKEN")

# ─── Support ───────────────────────────────────
SUPPORT_CHANNEL = getenv("SUPPORT_CHANNEL", "")
SUPPORT_CHAT = getenv("SUPPORT_CHAT", "")

# ─── Assistant ─────────────────────────────────
AUTO_LEAVING_ASSISTANT = getenv("AUTO_LEAVING_ASSISTANT", "True")
AUTO_LEAVE_ASSISTANT_TIME = int(getenv("ASSISTANT_LEAVE_TIME", "9000"))

# ─── Server Limits ─────────────────────────────
SERVER_PLAYLIST_LIMIT = int(getenv("SERVER_PLAYLIST_LIMIT", "3000"))
PLAYLIST_FETCH_LIMIT = int(getenv("PLAYLIST_FETCH_LIMIT", "25"))
SONG_DOWNLOAD_DURATION = int(getenv("SONG_DOWNLOAD_DURATION", "9999999"))
SONG_DOWNLOAD_DURATION_LIMIT = int(
    getenv("SONG_DOWNLOAD_DURATION_LIMIT", "9999999")
)

# ─── Spotify ───────────────────────────────────
SPOTIFY_CLIENT_ID = getenv("SPOTIFY_CLIENT_ID", "")
SPOTIFY_CLIENT_SECRET = getenv("SPOTIFY_CLIENT_SECRET", "")

# ─── Telegram File Limits ──────────────────────
TG_AUDIO_FILESIZE_LIMIT = int(
    getenv("TG_AUDIO_FILESIZE_LIMIT", "5242880000")
)
TG_VIDEO_FILESIZE_LIMIT = int(
    getenv("TG_VIDEO_FILESIZE_LIMIT", "5242880000")
)

# ─── Session Strings ───────────────────────────
STRING1 = getenv("STRING_SESSION")
STRING2 = getenv("STRING_SESSION2")
STRING3 = getenv("STRING_SESSION3")
STRING4 = getenv("STRING_SESSION4")
STRING5 = getenv("STRING_SESSION5")
STRING6 = getenv("STRING_SESSION6")
STRING7 = getenv("STRING_SESSION7")

# ─── Runtime Variables ─────────────────────────
BANNED_USERS = filters.user()
adminlist = {}
lyrical = {}
votemode = {}
autoclean = []
confirmer = {}

DEBUG_IGNORE_LOG = (
    getenv("DEBUG_IGNORE_LOG", "False").lower() == "true"
)

LOG_GROUP_ID = int(getenv("LOG_GROUP_ID", getenv("LOGGER_ID", "0")))
SUPPORT_GROUP = getenv("SUPPORT_GROUP", SUPPORT_CHAT)

# ─── VOIDRYN Welcome Image ─────────────────────
START_IMG_URL = getenv("START_IMG_URL", "")
START_IMG_URLS = (
    START_IMG_URL.split(",") if START_IMG_URL else []
)

PING_IMG_URL = getenv("PING_IMG_URL", START_IMG_URL)

PLAYLIST_IMG_URL = getenv("PLAYLIST_IMG_URL", START_IMG_URL)
STATS_IMG_URL = getenv("STATS_IMG_URL", START_IMG_URL)
TELEGRAM_AUDIO_URL = getenv("TELEGRAM_AUDIO_URL", START_IMG_URL)
TELEGRAM_VIDEO_URL = getenv("TELEGRAM_VIDEO_URL", START_IMG_URL)
STREAM_IMG_URL = getenv("STREAM_IMG_URL", START_IMG_URL)
SOUNCLOUD_IMG_URL = getenv("SOUNCLOUD_IMG_URL", START_IMG_URL)
YOUTUBE_IMG_URL = getenv("YOUTUBE_IMG_URL", START_IMG_URL)
SPOTIFY_ARTIST_IMG_URL = getenv("SPOTIFY_ARTIST_IMG_URL", START_IMG_URL)
SPOTIFY_ALBUM_IMG_URL = getenv("SPOTIFY_ALBUM_IMG_URL", START_IMG_URL)
SPOTIFY_PLAYLIST_IMG_URL = getenv("SPOTIFY_PLAYLIST_IMG_URL", START_IMG_URL)

# ─── Helpers ───────────────────────────────────
def time_to_seconds(time: str) -> int:
    return sum(
        int(x) * 60**i
        for i, x in enumerate(reversed(time.split(":")))
    )

DURATION_LIMIT = int(time_to_seconds(f"{DURATION_LIMIT_MIN}:00"))

# ─── Validate Support URLs ─────────────────────
for name, url in (
    ("SUPPORT_CHANNEL", SUPPORT_CHANNEL),
    ("SUPPORT_CHAT", SUPPORT_CHAT),
):
    if url and not re.match(r"https?://", url):
        raise SystemExit(
            f"[ERROR] {name} must start with https://"
        )
