import asyncio
import importlib

from pyrogram import idle
from pyrogram.types import BotCommand
from pytgcalls.exceptions import NoActiveGroupCall

import config
from VIVAANXMUSIC import LOGGER, app, userbot
from VIVAANXMUSIC.core.call import JARVIS
from VIVAANXMUSIC.misc import sudo
from VIVAANXMUSIC.plugins import ALL_MODULES
from VIVAANXMUSIC.utils.database import get_banned_users, get_gbanned
from VIVAANXMUSIC.utils.lyrics import close_lyrics_http_client
from config import BANNED_USERS

BOT_COMMANDS = [
    BotCommand("start", "Botu başlat"),
    BotCommand("help", "Yardım menüsünü aç"),
    BotCommand("play", "Sesli sohbette müzik çal"),
    BotCommand("vplay", "Sesli sohbette video oynat"),
    BotCommand("song", "Şarkı indir"),
    BotCommand("spotify", "Spotify parçasını ses olarak indir"),
    BotCommand("apple", "Apple Music parçasını ses olarak indir"),
    BotCommand("lyrics", "Şarkı sözü ara ve getir"),
    BotCommand("queue", "Geçerli kuyruğu göster"),
    BotCommand("player", "Oynatıcı kontrollerini aç"),
    BotCommand("autoplay", "Benzer şarkı otomatik oynatmayı değiştir"),
    BotCommand("vcnotify", "Sesli sohbet katılım bildirimlerini değiştir"),
    BotCommand("gpt", "AI asistana sor"),
    BotCommand("claude", "Claude tarzı AI yanıtı al"),
    BotCommand("geminivision", "Yanıtlanan görseli analiz et"),
    BotCommand("editimg", "Yanıtlanan görseli AI ile düzenle"),
    BotCommand("getdraw", "AI görseli oluştur"),
    BotCommand("genvid", "Kısa AI videosu oluştur"),
    BotCommand("upscale", "Yanıtlanan görseli iyileştir"),
    BotCommand("rmbg", "Görsel arka planını kaldır"),
    BotCommand("weather", "Hava durumu bilgisi al"),
    BotCommand("insta", "Instagram medyası indir"),
    BotCommand("youtube", "YouTube bağlantısı indir"),
    BotCommand("facebook", "Facebook medyası indir"),
    BotCommand("x", "X/Twitter medyası indir"),
    BotCommand("snap", "Snapchat medyası indir"),
    BotCommand("tiktok", "TikTok medyası indir"),
    BotCommand("movie", "Film bilgisi ara"),
    BotCommand("news", "Konuyla ilgili son haberleri al"),
    BotCommand("encrypt", "Özel mesajda yanıtlanan içeriği şifrele"),
    BotCommand("decrypt", "Tek kullanımlık şifreyi çöz"),
    BotCommand("settings", "Grup ayarlarını aç"),
    BotCommand("ping", "Bot durumunu kontrol et"),
]


async def init():
    if (
        not config.STRING1
        and not config.STRING2
        and not config.STRING3
        and not config.STRING4
        and not config.STRING5
    ):
        LOGGER(__name__).error(
            "Yardımcı oturumu doldurulmamış, lütfen Pyrogram oturumu girin."
        )
        exit()

    await sudo()

    try:
        users = await get_gbanned()
        for user_id in users:
            BANNED_USERS.add(user_id)
        users = await get_banned_users()
        for user_id in users:
            BANNED_USERS.add(user_id)
    except Exception:
        pass

    await app.start()
    await app.set_bot_commands(BOT_COMMANDS)
    await userbot.start()
    await JARVIS.start()

    try:
        await JARVIS.stream_call(
            "http://docs.evostream.com/sample_content/assets/sintel1m720p.mp4"
        )
    except NoActiveGroupCall:
        LOGGER("VIVAANXMUSIC").error(
            "Lütfen log grubunuzun/kanalınızın sesli sohbetini açın.\n\nBot durduruldu."
        )
        exit()
    except Exception:
        pass

    await JARVIS.decorators()
    for all_module in ALL_MODULES:
        importlib.import_module("VIVAANXMUSIC.plugins" + all_module)

    LOGGER("VIVAANXMUSIC.plugins").info("Modüller yüklendi.")
    LOGGER("VIVAANXMUSIC").info(
        "\x41\x6e\x6e\x69\x65\x20\x4d\x75\x73\x69\x63\x20\x52\x6f\x62\x6f\x74\x20\x53\x74\x61\x72\x74\x65\x64\x20\x53\x75\x63\x63\x65\x73\x73\x66\x75\x6c\x6c\x79\x2e\x2e\x2e"
    )
    await idle()
    try:
        weather_plugin = importlib.import_module("VIVAANXMUSIC.plugins.Kishu.weather")
        await weather_plugin.close_weather_http_client()
    except Exception:
        pass
    try:
        song_plugin = importlib.import_module("VIVAANXMUSIC.plugins.tools.song")
        await song_plugin.close_song_http_client()
    except Exception:
        pass
    await close_lyrics_http_client()
    await app.stop()
    await userbot.stop()
    LOGGER("VIVAANXMUSIC").info("Müzik botu durduruluyor...")


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(init())
