from pyrogram import filters
import random
from VIVAANXMUSIC import app


def get_random_message(love_percentage):
    if love_percentage <= 30:
        return random.choice([
            "Aşk havada ama biraz kıvılcıma ihtiyacı var.",
            "Güzel bir başlangıç, ama gelişecek yer var.",
            "Güzel bir şeyin sadece başlangıcı."
        ])
    elif love_percentage <= 70:
        return random.choice([
            "Güçlü bir bağ var. Onu beslemeye devam edin.",
            "İyi bir şansınız var. Üzerine emek verin.",
            "Aşk filizleniyor, devam edin."
        ])
    else:
        return random.choice([
            "Harika! Tam uyumlu bir eşleşme!",
            "Mükemmel eşleşme! Bu bağı değerli tutun.",
            "Birlikte olmak için yaratılmışsınız. Tebrikler!"
        ])


@app.on_message(filters.command("love", prefixes="/"))
async def love_command(client, message):
    command, *args = message.text.split(" ")
    if len(args) >= 2:
        name1 = args[0].strip()
        name2 = args[1].strip()

        love_percentage = random.randint(10, 100)
        love_message = get_random_message(love_percentage)

        response = f"{name1}💕 + {name2}💕 = {love_percentage}%\n\n{love_message}"
    else:
        response = "Lütfen /love komutundan sonra iki isim yazın.\nÖrnek: `/love Ayşe Mehmet`"

    await app.send_message(message.chat.id, response)
