# Thursday 3 December 2026 — The World in One Day

[![competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xingxing717/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xingxing717/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A newspaper front page summing up Thursday 3 December 2026 in one image
(1024×1024 PNG, 170,516 bytes): 46 stories across 10 regions, a UTC
timeline strip, three illustrated headline stories, a schematic world map
with 12 numbered markers, a "Day in Numbers" bar, and a DATE CHECK box
naming three tempting stories deliberately left out because they are not
3 December news.

## Headlines

1. **Kyiv, day three** — a Russian strike on a shopping mall in Kyiv's
   Obolon district kills 4, the third straight day of daytime strikes;
   the previous day's toll across Ukraine was counted at 24 dead.
2. **Kim goes home** — Kim Jong Un wraps up his first state visit to
   China since 1982: tea with Xi Jinping, a Tianjin tour, then home by
   armoured train.
3. **The $3.5tn question** — Tesla and SpaceX are in heated talks to agree
   a merger by Christmas, which would be the biggest merger ever.

## Date discipline

Every story happened, or was first reported, on 3 December 2026, verified
against live reporting (Reuters, AP, BBC, CNBC, Bloomberg, WMO, national
wires). Deliberately excluded and named in the DATE CHECK box:

- Warren Buffett died **Tue 1 Dec** (tributes ran on 3 Dec).
- The Mauritania migrant boat sank **1 Dec**; the toll of 224 was
  reported **2 Dec**.
- The MLB lockout began **00:01 ET 2 Dec**.

## Build

```sh
python3 render.py   # writes entry.png (pure Pillow, no network, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```

`render.py` is deterministic: two runs produce byte-identical `entry.png`
(sha256 `f66e7d5564c270529e675fbaadf28f1d3b2a247bd9d97467d8a0556d690954e7`).

`main.ts` only copies `entry.png` to `MAKEFUN_OUTPUT_DIR` — it never
re-renders inside the scorer.

## Story tags

`C` = confirmed · `R` = reported · `CL` = claim (per-story source tags in
the region-by-region grid).

## License

MIT — see LICENSE.
