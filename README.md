[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hyugapf01-hash/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hyugapf01-hash/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
# The World Daily — Friday, 4 December 2026

[![make.fun competition](https://img.shields.io/badge/make.fun-news--image--20261204-blue)](https://make.fun/c/news-image-20261204)
[![repo](https://img.shields.io/badge/repo-news--image--20261204-lightgrey)](https://github.com/hyugapf01-hash/news-image-20261204)
[![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

One image that sums up 4 December 2026's world news: a newspaper front
page, drawn from scratch with Python and Pillow. No photos, no stock art —
every rule, headline and the dusk skyline over Kyiv is rendered in code.

## What the front page shows

**Lead — Kyiv:** Russian strikes hit the city for a third straight day. A
missile hit a shopping mall, killing at least 5 people, and the opera
house was damaged.

**Washington:** US senators grilled Nvidia chief Jensen Huang, while the
DOJ subpoenaed Nvidia in a chip-smuggling probe.

**Climate:** The strongest El Niño ever recorded is set to peak in
December–January, the UN says.

**New Delhi:** India's Parliament passed the women's reservation and
Delimitation Bills — 850 seats, a 33% quota for women.

**Gaza:** A storm killed a five-year-old and damaged the shelters of
around 5,000 displaced families.

**Also today:** the UAE withdraws from the Quad on Sudan; a magnitude 5.5
quake in Turkey's Çorum province; Kim Jong Un wraps his Beijing state
visit (Tianjin); the UN seeks $2.8bn for hunger in the Horn of Africa; an
AI-assisted proof of the Riemann Hypothesis, with the Clay Institute
weighing the $1M prize; a Japanese robot solves a Rubik's Cube in 0.081s,
a world record; Gukesh draws game 7 vs Sindarov in Geneva; Bad Bunny tops
Spotify 2026 with ~20bn streams; Norway's ruling party moves to axe the
Nobel Peace Prize committee chief.

## Files

- `draw_entry.py` — the whole front page: masthead, lead story, skyline
  illustration, columns and the "Also today" briefs.
- `entry.png` — the rendered front page (1024×1024).
- `main.ts` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default
  `./output`) and verifies the copy.

## How it runs

```bash
python3 draw_entry.py   # renders entry.png (1024x1024)
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

`draw_entry.py` needs Pillow and the DejaVu fonts bundled with most Linux
distros. `main.ts` runs on Node 22+ with no dependencies: it copies the
rendered image into the output directory and checks the copy's size and
PNG signature before reporting success.

## License

MIT — see [LICENSE](LICENSE).
