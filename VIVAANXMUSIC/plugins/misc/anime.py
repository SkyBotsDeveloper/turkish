from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.enums import ParseMode
from VIVAANXMUSIC import app
import httpx
import re


async def get_anime_info(anime_name):
    url = 'https://graphql.anilist.co'
    query = '''
    query ($anime: String) {
      Media (search: $anime, type: ANIME) {
        id
        title {
          romaji
          english
          native
        }
        description(asHtml: false)
        episodes
        status
        averageScore
        coverImage {
          large
        }
      }
    }
    '''
    variables = {"anime": anime_name}
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.post(url, json={'query': query, 'variables': variables})

    data = response.json()

    if 'errors' in data:
        return None, f"❌ Hata: {data['errors'][0]['message']}"

    return data['data']['Media'], None


def clean_description(desc):
    if not desc:
        return "Açıklama yok."
    desc = re.sub(r"<br\s*/?>", "\n", desc)
    desc = re.sub(r"<[^>]+>", "", desc)
    return desc.strip()[:800] + "..." if len(desc) > 800 else desc


@app.on_message(filters.command("anime"))
async def anime_info(client: Client, message: Message):
    if len(message.command) < 2:
        return await message.reply_text(
            "❌ Lütfen bir anime adı girin.\n\nÖrnek: `/anime Naruto`",
            parse_mode=ParseMode.MARKDOWN
        )

    anime_name = " ".join(message.command[1:])
    result, error = await get_anime_info(anime_name)

    if not result:
        return await message.reply_text(
            error or "❌ Anime bulunamadı.",
        )

    title = result['title']['romaji']
    english = result['title'].get('english')
    native = result['title']['native']
    episodes = result.get('episodes', 'Yok')
    status = result.get('status', 'Yok')
    score = result.get('averageScore', 'Yok')
    desc = clean_description(result.get('description'))
    image = result['coverImage']['large']

    english_line = f"**🇺🇸 Başlık (İngilizce):** {english}\n" if english else ""

    caption = (
        f"**🎌 Başlık (Romaji):** {title}\n"
        f"{english_line}"
        f"**🈶 Başlık (Yerel):** {native}\n"
        f"**📺 Bölüm:** {episodes}\n"
        f"**📊 Puan:** {score}/100\n"
        f"**📌 Durum:** {status}\n\n"
        f"**📝 Açıklama:**\n{desc}"
    )

    await message.reply_photo(
        image,
        caption=caption,
        parse_mode=ParseMode.MARKDOWN
    )
