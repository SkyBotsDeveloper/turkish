from pyrogram import filters
from pyrogram.enums import ParseMode
import asyncio
import requests
from VIVAANXMUSIC import app


def get_pypi_info(package_name):
    try:
        api_url = f"https://pypi.org/pypi/{package_name}/json"
        response = requests.get(api_url, timeout=12)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"PyPI bilgisi alınırken hata: {e}")
        return None


@app.on_message(filters.command("pypi"))
async def pypi_info_command(client, message):
    if len(message.command) < 2:
        return await message.reply_text(
            "**❌ Lütfen bir Python paket adı girin.**\n\nÖrnek: `/pypi requests`",
            parse_mode=ParseMode.MARKDOWN
        )

    package_name = message.command[1]
    pypi_info = await asyncio.to_thread(get_pypi_info, package_name)

    if pypi_info:
        info = pypi_info['info']
        project_urls = info.get('project_urls') or {}
        project_url = project_urls.get('Homepage') or info.get('home_page') or 'Yok'

        info_message = (
            f"📦 **Paket adı:** `{info['name']}`\n"
            f"🆕 **Son sürüm:** `{info['version']}`\n"
            f"📝 **Açıklama:** {info['summary'] or 'Açıklama yok.'}\n"
            f"🔗 **Proje URL:** [Buraya tıklayın]({project_url})"
        )

        await message.reply_text(info_message, parse_mode=ParseMode.MARKDOWN)
    else:
        await message.reply_text(
            "**❌ Lütfen geçerli bir Python paket adı girin.**\n"
            "Yazım hatası olabilir veya PyPI üzerinde yayımlanmamış olabilir.",
            parse_mode=ParseMode.MARKDOWN
        )
