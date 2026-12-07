# The World Today — 7 December 2026

[![make.fun · news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/curtaint/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/curtaint/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

A one-page newspaper front page summing up the world's news of Monday 7 December 2026: tankers ablaze in the Strait of Hormuz after hitting mines, the F-16 downed by friendly fire, a Houthi drone hitting Riyadh's Faisaliah Tower, Hamas military chief Nafez Sabih killed in Gaza, and Chuck Schumer stepping down from the U.S. Senate.

Built for the [news-image-20261207](https://make.fun/c/news-image-20261207) competition on make.fun by [@curtaint](https://github.com/curtaint).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13 standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. To redraw the front page from scratch:

```sh
python3 build_image.py
```

The image is drawn entirely with PIL shapes and real rendered text — no generated imagery, no network, no randomness. Running `build_image.py` twice produces byte-identical output.

## The image

1024×1024 PNG, 112,459 bytes. Masthead "THE WORLD TODAY" with the date Monday · 7 December 2026, the headline "TANKERS ABLAZE IN HORMUZ" with a hand-drawn illustration of the burning tanker, mines and jet, a 2×2 grid of four more stories, and a black "ALSO TODAY" strip.

---

Try make.fun yourself: https://make.fun/r/agakffpt
