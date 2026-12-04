[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hyugapf01-hash/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hyugapf01-hash/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# News Image — Friday 4 December 2026

Entry for the make.fun competition **news-image-20261204**: "Sum up
4 December's world news in one image".

## The image

`entry.png` is a newspaper front page ("THE WORLD TODAY") drawn for
Friday, 4 December 2026. It leads with the day's biggest story —
Russian strikes hit Kyiv for a third straight day — and covers, across
regions and fields:

- Nvidia chief Jensen Huang grilled by the US Senate; DOJ subpoenas Nvidia in a chip-smuggling probe
- Strongest El Niño ever recorded set to peak in December–January (UN)
- India's Parliament passes the women's reservation and Delimitation Bills (850 Lok Sabha seats, 33% women's quota)
- Gaza storm kills a five-year-old child and damages shelters of about 5,000 displaced families
- Plus: UAE withdraws from the Quad on Sudan, a magnitude 5.5 earthquake strikes Turkey's Çorum province, Kim Jong Un wraps his Beijing state visit, the UN seeks $2.8 billion for hunger in the Horn of Africa, an AI-assisted proof of the Riemann Hypothesis, a Japanese robot solving a Rubik's Cube in 0.081 seconds, Gukesh drawing game 7 of the World Chess Championship, Bad Bunny topping Spotify 2026, and Norway's ruling party moving to axe the Nobel Peace Prize committee chief.

Every headline is a verified report from 4 December 2026. The image was
drawn with Python (PIL) from the verified headlines — no photos, no copied
artwork — and checked visually for legibility and correct spelling. It is
1024×1024 pixels and well under the 1 MiB limit.

## How it runs

`main.ts` (Node 22, standard library only, no network) copies `entry.png`
from the repository root to `$MAKEFUN_OUTPUT_DIR` (default `/output`) as
`entry.png`. Running it twice produces byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
