# bilalsafdar4130.github.io

The Enigvra Studio website, served by GitHub Pages from `main`:
<https://bilalsafdar4130.github.io/>

| Path | What |
|---|---|
| `index.html` | Studio portfolio: SparkLogic (on Google Play), online play (Stickbot Brawl, B_RC: Vertex Racer), every game in development with filters, apps, how we build, and a privacy section (per-game table, EU/UK/Swiss and US rights, this website). **Generated** by `tools/build_index.py`: edit the data there, then run `python3 tools/build_index.py index.html` |
| `tools/build_index.py` | The game list (name, pitch, privacy profile, policy page) and the page template |
| `sparklogic/` | The SparkLogic landing page (formerly the site's home page) |
<<<<<<< HEAD
| `assets/` | Studio logo and favicon (from `bilalsafdar4130/privacy-policies`), game icons in `assets/games/` (160 px WebP, from the same artwork as each game's launcher icon; each game's look is described in its repo's `docs/ART_STYLE.md` and summarised in `LOOK` in `tools/build_index.py`) |
=======
| `assets/` | Studio logo and favicon (from `bilalsafdar4130/privacy-policies`), game icons in `assets/games/` (160 px WebP, from the same artwork as each game's launcher icon; each game's look is described in its repo's `ART_DIRECTION.md` and summarised in `LOOK` in `tools/build_index.py`) |
>>>>>>> 3e466922923b4b3b2a0ec7e5f18ba5ec41e2e71d
| `app-ads.txt` | AdMob's authorised-seller file. **Must stay at the site root**, unchanged, or ads stop serving |

The full privacy policies live in
[`bilalsafdar4130/privacy-policies`](https://github.com/bilalsafdar4130/privacy-policies)
(<https://bilalsafdar4130.github.io/privacy-policies/>); the summaries here must
agree with them. When a game goes live on Google Play, move it from `GAMES` to
the "On Google Play now" section in `tools/build_index.py` with a link to
`https://play.google.com/store/apps/details?id=<package>`, and update the stats.

© 2026 Bilal Safdar, trading as Enigvra Studio. All rights reserved; see `LICENSE`.
