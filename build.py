#!/usr/bin/env python3
"""Generate a static page for every game in games.json, plus a sitemap.

Runs at deploy time (see .github/workflows/static.yml), before the Pages
artifact is uploaded. The output is a build artifact and is kept out of
the repository via .gitignore:

    game/<slug>/index.html   one page per game (title, meta, iframe)
    sitemap-games.xml        one <url> per game page

The page layout mirrors game/index.html, but the title, description and
iframe source are baked in, so the URL, link previews and (for most
games) the game itself work without JavaScript. game.js still hydrates
the page for favorites, sharing and fullscreen.

    python3 build.py
"""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://louis141414.github.io/playyyy/"
GAMES_JSON = ROOT / "games.json"
GAME_DIR = ROOT / "game"
SITEMAP_PATH = ROOT / "sitemap-games.xml"

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <base href="../../">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#070707">
    <meta name="description" id="page-description" content="{{DESCRIPTION}}">
    <meta property="og:site_name" content="Playyyy">
    <meta property="og:type" content="website">
    <meta property="og:title" id="og-title" content="{{TITLE}}">
    <meta property="og:description" id="og-description" content="{{DESCRIPTION}}">
    <meta property="og:url" id="og-url" content="{{OG_URL}}">
    <meta property="og:image" content="https://louis141414.github.io/playyyy/assets/images/social-image.png">
    <meta property="og:image:type" content="image/png">
    <meta property="og:image:width" content="960">
    <meta property="og:image:height" content="540">
    <meta property="og:image:alt" content="{{GAME_NAME_ALT}}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{{TITLE}}">
    <meta name="twitter:description" content="{{DESCRIPTION}}">
    <meta name="twitter:image" content="https://louis141414.github.io/playyyy/assets/images/social-image.png">
    <link rel="canonical" href="{{OG_URL}}">
    <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
    <link rel="icon" type="image/png" sizes="192x192" href="assets/images/app-icon-192.png">
    <link rel="apple-touch-icon" href="assets/images/app-icon-192.png">
    <link rel="manifest" href="manifest.json">
    <title>{{TITLE}}</title>
    <script src="assets/js/theme.js"></script>
    <link rel="stylesheet" href="assets/css/style.css">
    <script src="assets/js/utm.js" defer></script>
</head>
<body>
    <noscript>
        <p class="noscript-warning">JavaScript is disabled. The game below should still run, but favorites, sharing and fullscreen need JavaScript.</p>
    </noscript>
    <header>
        <h1 id="game-title">{{GAME_NAME}}</h1>
        <a class="game-home-link" id="game-home-link" href="./">
            <svg class="ui-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
                <path d="M19 12H5m7 7-7-7 7-7"></path>
            </svg>
            Back to Games
        </a>
        <button class="theme-toggle" id="theme-toggle" data-theme-toggle type="button" aria-label="Switch to light mode">Light mode</button>
        <button class="fullscreen-btn" id="share-btn" type="button" aria-label="Share this game" title="Share this game">
            <svg class="ui-icon share-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
                <circle cx="18" cy="5" r="2.6"></circle>
                <circle cx="6" cy="12" r="2.6"></circle>
                <circle cx="18" cy="19" r="2.6"></circle>
                <path d="m8.4 10.8 7.2-4.2M8.4 13.2l7.2 4.2"></path>
            </svg>
        </button>
        <button class="fullscreen-btn" id="fullscreen-btn" type="button" aria-label="Enter fullscreen" title="Enter fullscreen">
            <svg class="ui-icon fullscreen-enter-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
                <path d="M8 3H5a2 2 0 0 0-2 2v3m13-5h3a2 2 0 0 1 2 2v3M3 16v3a2 2 0 0 0 2 2h3m8 0h3a2 2 0 0 0 2-2v-3"></path>
            </svg>
            <svg class="ui-icon fullscreen-exit-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
                <path d="M8 3v5H3m13-5v5h5M3 16h5v5m13-5h-5v5"></path>
            </svg>
        </button>
    </header>

    <main id="game-container" class="glass">
        <div class="game-frame-wrap">
            <iframe id="game-iframe" title="{{GAME_NAME_ALT}}" tabindex="0" allowfullscreen sandbox="allow-scripts allow-same-origin allow-forms allow-pointer-lock allow-downloads" src="{{GAME_URL}}"></iframe>
            <section class="game-loading" id="game-loading" aria-live="polite" hidden>
                <div class="game-loading-card">
                    <img class="game-loading-logo" src="assets/favicon.svg" alt="Playyyy logo">
                    <p class="game-loading-brand">PLAYYYY</p>
                    <h2 id="game-loading-title">Loading game</h2>
                    <progress id="game-download-progress" aria-label="Download progress" hidden></progress>
                    <div class="game-loading-indeterminate" id="game-loading-indeterminate" role="progressbar" aria-label="Loading game"></div>
                    <p id="game-loading-status">Preparing game...</p>
                    <button class="theme-toggle" id="game-download-retry" type="button" hidden>Try again</button>
                </div>
            </section>
        </div>
        <p class="game-start-hint">Click inside the game if prompted. If it stays blank, refresh once; if it persists, your browser may not support that game's features. Report broken games below.</p>
        <div class="description" id="description">
            <div class="game-meta">
                <div>
                    Enjoy playing <strong>{{GAME_NAME}}</strong>!<br>
                    <small>Full screen recommended (F11)</small>
                </div>
            </div>
        </div>
        <a class="game-stats-link" href="https://statcounter.com/p13299407/?guest=1" target="_blank" rel="noopener noreferrer">Site statistics</a>
    </main>
    <div class="offline-indicator" id="offline-indicator" role="status" hidden>You are offline. The app shell is available; games may need an internet connection.</div>

    <footer class="site-footer">
        <div class="footer-about">
            <h2>About Playyyy</h2>
            <p>Free browser games, ready to play without downloads or an account.</p>
        </div>
        <p class="footer-privacy">Favorites and theme preferences stay in your browser. Visits to this site may be measured with StatCounter.</p>
        <p class="footer-credits">Games belong to their respective creators. Playyyy is an independent game directory.</p>
        <nav class="footer-links" aria-label="Footer">
            <span>Playyyy Web v0.44</span>
            <a href="https://github.com/louis141414/playyyy" target="_blank" rel="noopener noreferrer">GitHub</a>
            <a href="assets/Terms.pdf">Terms and legal notice</a>
        </nav>
    </footer>

    <script src="assets/js/main.js"></script>
    <script src="assets/js/game.js"></script>
</body>
</html>
"""

SITEMAP_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{{ENTRIES}}
</urlset>
"""

SITEMAP_ENTRY = """    <url>
        <loc>{loc}</loc>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>"""


def game_slug(url):
    """Return the games/<slug> folder name for a games.json URL."""
    match = re.match(r"^\.?/?games/([^/]+)/", url or "")
    return match.group(1) if match else None


def main():
    games = json.loads(GAMES_JSON.read_text(encoding="utf-8"))
    if not isinstance(games, list):
        raise SystemExit("games.json does not contain a list")

    seen = {}
    entries = []
    for game in games:
        name = game.get("name")
        url = game.get("url")
        slug = game_slug(url)
        if not name or not slug:
            print(f"skipped (no slug): {name or url}")
            continue
        if slug.lower() == "index.html" or slug in seen:
            print(f"skipped (duplicate slug '{slug}'): {name}")
            continue
        if not (ROOT / url.lstrip("./")).exists():
            print(f"skipped (missing game folder): {name} -> {url}")
            continue

        seen[slug] = name
        title = f"Play {name} free online | Playyyy"
        description = f"Play {name} free in your browser on Playyyy. No download or account required."
        page_url = f"{SITE_URL}game/{slug}/"

        page = (
            PAGE_TEMPLATE
            .replace("{{TITLE}}", escape(title, quote=True))
            .replace("{{DESCRIPTION}}", escape(description, quote=True))
            .replace("{{GAME_NAME}}", escape(name))
            .replace("{{GAME_NAME_ALT}}", escape(f"{name} game", quote=True))
            .replace("{{OG_URL}}", escape(page_url, quote=True))
            .replace("{{GAME_URL}}", escape(url, quote=True))
        )
        target = GAME_DIR / slug / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8", newline="\n")
        entries.append(SITEMAP_ENTRY.format(loc=escape(page_url)))

    SITEMAP_PATH.write_text(
        SITEMAP_TEMPLATE.replace("{{ENTRIES}}", "\n".join(entries)),
        encoding="utf-8",
        newline="\n",
    )
    print(f"generated {len(seen)} game pages and sitemap-games.xml")


if __name__ == "__main__":
    main()
