import html

import httpx
from pyrogram import Client, filters
from pyrogram.enums import ParseMode
from pyrogram.types import Message

from VIVAANXMUSIC import app


TMDB_API_KEY = "23c3b139c6d59ebb608fe6d5b974d888"
TMDB_BASE = "https://api.themoviedb.org/3"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    )
}


async def _tmdb_get_json(client: httpx.AsyncClient, path: str, params: dict) -> dict:
    last_error = None
    for _ in range(3):
        try:
            response = await client.get(f"{TMDB_BASE}{path}", params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as exc:
            last_error = exc
    raise last_error or httpx.HTTPError("TMDB request failed.")


def _escape(text) -> str:
    return html.escape(str(text)) if text not in (None, "") else "Yok"


async def get_movie_info(query: str) -> str:
    async with httpx.AsyncClient(timeout=15.0, headers=HEADERS, trust_env=False) as client:
        search_data = await _tmdb_get_json(
            client,
            "/search/movie",
            {"api_key": TMDB_API_KEY, "query": query, "include_adult": "false"},
        )

        if not search_data.get("results"):
            return "Film bulunamadı."

        movie = search_data["results"][0]
        details_data = await _tmdb_get_json(
            client,
            f"/movie/{movie['id']}",
            {"api_key": TMDB_API_KEY, "append_to_response": "credits"},
        )

    credits = details_data.get("credits") or {}
    actors = ", ".join(actor["name"] for actor in credits.get("cast", [])[:5]) or "Yok"
    genres = ", ".join(item["name"] for item in details_data.get("genres", [])[:3]) or "Yok"

    revenue = details_data.get("revenue") or 0
    revenue_str = f"${revenue:,}" if revenue else "Kullanılamıyor"
    runtime = details_data.get("runtime")
    runtime_str = f"{runtime} dk" if runtime else "Yok"

    return (
        f"🎬 <b>Başlık:</b> {_escape(details_data.get('title') or movie.get('title'))}\n"
        f"📅 <b>Yayın tarihi:</b> {_escape(details_data.get('release_date') or movie.get('release_date'))}\n"
        f"⭐ <b>Puan:</b> {_escape(details_data.get('vote_average'))}/10\n"
        f"🎭 <b>Öne çıkan oyuncular:</b> {_escape(actors)}\n"
        f"🎞 <b>Türler:</b> {_escape(genres)}\n"
        f"⏱ <b>Süre:</b> {_escape(runtime_str)}\n"
        f"💰 <b>Gişe:</b> {_escape(revenue_str)}\n\n"
        f"📝 <b>Özet:</b>\n{_escape(details_data.get('overview') or movie.get('overview'))}"
    )


@app.on_message(filters.command("movie"))
async def movie_command(client: Client, message: Message):
    if len(message.command) < 2:
        return await message.reply_text(
            "Lütfen bir film adı girin.\n\nÖrnek: `/movie Inception`",
            parse_mode=ParseMode.MARKDOWN,
        )

    movie_name = " ".join(message.command[1:])
    status = await message.reply_text("Film aranıyor...")

    try:
        info = await get_movie_info(movie_name)
        await status.edit_text(info, parse_mode=ParseMode.HTML, disable_web_page_preview=True)
    except httpx.HTTPError:
        await status.edit_text("Film bilgisi alınamadı.")
