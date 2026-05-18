import os
from typing import List

import yaml

DEFAULT_LANG = "tr"
languages = {}
languages_present = {}


def get_string(lang: str):
    # This fork is intentionally Turkish-only for user-facing bot text.
    return languages.get(DEFAULT_LANG, languages.get(lang))


def _load_language(code: str):
    with open(rf"./strings/langs/{code}.yml", encoding="utf8") as file:
        return yaml.safe_load(file)


try:
    languages["en"] = _load_language("en")
    languages[DEFAULT_LANG] = _load_language(DEFAULT_LANG)
    for item in languages["en"]:
        if item not in languages[DEFAULT_LANG]:
            languages[DEFAULT_LANG][item] = languages["en"][item]
    languages_present[DEFAULT_LANG] = languages[DEFAULT_LANG]["name"]
except Exception:
    print("Bot içindeki dil dosyasında bir sorun var.")
    exit()
