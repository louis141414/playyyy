#!/usr/bin/env python3
"""Generate the translated lander pages from the English source.

lander/en/index.html is the single source page. This script reads it,
injects the translated text from lander/i18n.js, and writes
lander/nl/index.html, lander/fr/index.html, lander/es/index.html and
lander/de/index.html. Run it after editing the English page or a
dictionary:

    python lander/build.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE_URL = "https://louis141414.github.io/playyyy/lander/"
GENERATED = ["nl", "fr", "es", "de"]


def unescape(value: str) -> str:
    value = value.replace("\\'", "'").replace("\\\\", "\\")
    return re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), value)


def dictionary_for(js: str, lang: str) -> dict:
    block = js.split(lang + ": {", 1)[1]
    block = block.split("\n        }", 1)[0]
    pairs = re.findall(r"'([^']+)':\s*'((?:[^'\\]|\\.)*)'", block)
    return {key: unescape(value) for key, value in pairs}


def build(lang: str, source: str, js: str) -> str:
    table = dictionary_for(js, lang)

    def repl(match):
        key = match.group(1)
        if key not in table:
            raise KeyError("missing dictionary key: " + key)
        return match.group(0)[: match.start(2) - match.start(0)] + table[key] + "</"

    html = re.sub(r'data-i18n="([^"]+)"[^>]*>([^<]*)</', repl, source)
    html = html.replace('<html lang="en">', '<html lang="' + lang + '">')

    html = re.sub(r"<title>.*?</title>", "<title>" + table["meta.title"] + "</title>", html, count=1)
    html = re.sub(r'(name="description" content=")[^"]*(")', r"\g<1>" + table["meta.description"] + r"\g<2>", html)
    html = re.sub(r'(property="og:description" content=")[^"]*(")', r"\g<1>" + table["meta.description"] + r"\g<2>", html)
    html = re.sub(r'(name="twitter:description" content=")[^"]*(")', r"\g<1>" + table["meta.description"] + r"\g<2>", html)
    html = re.sub(r'(property="og:title" content=")[^"]*(")', r"\g<1>" + table["meta.title"] + r"\g<2>", html)
    html = re.sub(r'(name="twitter:title" content=")[^"]*(")', r"\g<1>" + table["meta.title"] + r"\g<2>", html)

    html = html.replace(BASE_URL + "en/", BASE_URL + lang + "/")
    html = html.replace("window.LANG_DEFAULT = 'en'", "window.LANG_DEFAULT = '" + lang + "'")
    return html


def main() -> None:
    source = (ROOT / "en" / "index.html").read_text(encoding="utf-8")
    js = (ROOT / "i18n.js").read_text(encoding="utf-8")

    for lang in GENERATED:
        out = ROOT / lang / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(lang, source, js), encoding="utf-8", newline="\n")
        print("wrote", "lander/" + lang + "/index.html")


if __name__ == "__main__":
    main()
