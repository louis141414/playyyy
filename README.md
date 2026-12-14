<div align="center">
  <img src="./assets/favicon.svg" alt="Playyyy Logo" height="128">
  <h1>Playyyy</h1>
  <p><strong>Find your game. Hit Playyyy.</strong><br>
  Play popular browser games instantly. No downloads, no accounts, no ads.</p>

  <p>
    <a href="https://louis141414.github.io/playyyy/"><strong>Play Now</strong></a> ·
    <a href="https://github.com/louis141414/playyyy/issues/new?template=game_request.yml">Request a Game</a>
  </p>

  <p>
    <a href="https://github.com/louis141414/playyyy/actions/workflows/static.yml">
      <img src="https://img.shields.io/github/actions/workflow/status/louis141414/playyyy/static.yml?branch=main&style=flat-square&label=deploy" alt="Deploy status">
    </a>
    <img src="https://img.shields.io/github/stars/louis141414/playyyy?style=flat-square" alt="Stars">
    <img src="https://img.shields.io/github/license/louis141414/playyyy?style=flat-square" alt="License">
    <img src="https://img.shields.io/github/last-commit/louis141414/playyyy?style=flat-square" alt="Last commit">
  </p>
</div>

> **Playyyy is in beta.** Game data such as favorites and save files lives in your browser and **can be lost at any time**. The browser may clear it, or site updates may reset it. Nothing is backed up.

## Features

- Browse and search 140+ games, filter by category, or let the daily pick decide
- Save favorites in your browser, plus a recently played row
- Spin the wheel when you can't decide
- Dark and light themes, synced across tabs
- Installable as a PWA, with offline access to the site shell
- Keyboard-friendly controls, labeled UI, and `/` to focus search

## How game links work

Every game gets its own shareable URL:

```
https://louis141414.github.io/playyyy/game/geometrydash/
```

These pages are generated from `games.json` at deploy time. They exist on the live site but are not stored in the repository.

## Repository Layout

| Path | What it is |
|---|---|
| `index.html` / `404.html` | Site entry pages |
| `game/index.html` | Shared game page template |
| `build.py` | Generates the per-game pages and `sitemap-games.xml` at deploy time |
| `games.json` | The game catalog (titles, categories, links) |
| `games/<game-name>/` | Per-game folders, kept as-is because games rely on relative paths |
| `assets/` | JavaScript, styles, thumbnails, icons |
| `manifest.json` / `service-worker.js` | PWA files, at the site root |

## Running Locally

```bash
git clone https://github.com/louis141414/playyyy.git
cd playyyy
python3 -m http.server 8000
```

Note: the per-game pages only exist on the live site. To test them locally, run `python build.py` once first. The output stays git-ignored.

Offline use: install Playyyy from your browser menu (or add to home screen). The service worker caches the site shell; games themselves may still need an internet connection.

## Privacy

Theme preference and favorites are stored in your browser's local storage and are never sent to a server. Visits may be measured with StatCounter. See the Privacy Notice in [`assets/Terms.pdf`](assets/Terms.pdf).

## Games & Third-Party Content

Playyyy hosts browser games created by third parties. Those games remain the property of their respective owners; Playyyy claims no ownership of any third-party game, character, name, or artwork.

If you own rights to a listed game and want it removed or changed, see the Takedown Policy in [`assets/Terms.pdf`](assets/Terms.pdf).

## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-change`)
3. Commit your changes and open a Pull Request

For bugs or ideas, [open an issue](https://github.com/louis141414/playyyy/issues). Game suggestions should include the game's name, a link to a browser-playable version the creator has made available, and confirmation that the creator permits its use on this site.

## License

The **code** in this repository (HTML, CSS, JavaScript, docs) is licensed under the [MIT License](LICENSE).

This license does **not** apply to third-party games, names, logos, or artwork, which remain the property of their owners.

---

<div align="center">

Made by [@louis141414](https://github.com/louis141414) · [Donate on Ko-fi](https://ko-fi.com/nietnormalemeneer)

</div>
