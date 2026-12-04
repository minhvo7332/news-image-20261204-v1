# Friday 4 December 2026: 33 stories, 6 continents, one front page and a map

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/minhvo7332/news-image-20261204-v1/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/minhvo7332/news-image-20261204-v1/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Built for [make.fun's news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204) ($100 in USDC).

One image that sums up Friday 4 December 2026's world news: 3 lead stories,
20 more in the grid, 10 in the wire ticker, and an 8-marker world map.

## What it is

- `entry.png` — the front page (1024x1024, PNG, under 1 MiB), rendered at
  build time by `draw_frontpage.py` with Pillow. Every headline was written
  for this page from 4 December 2026 reports.
- `main.py` — the entry point: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (stdlib only, no network, deterministic).
- `draw_frontpage.py` — the renderer (Pillow). Run it to rebuild `entry.png`;
  repeated runs produce byte-identical output.

## The day, in brief

Bitcoin crashed to a two-year low on a post-quantum encryption warning;
Ukraine answered three days of Russian strikes with a huge drone wave as
Kyiv marked a day of mourning; Nvidia's chief was grilled in the US Senate
over chips reaching China. India cleared women's reservation bills, the UAE
left the Sudan Quad, and the UN appealed for $2.8bn against hunger in the
Horn of Africa.

## Build

```sh
python3 draw_frontpage.py   # rebuilds entry.png (deterministic)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Competition

make.fun `news-image-20261204` — "Sum up 4 December's world news in one
image". Entries close 2026-12-06 00:00 UTC.
