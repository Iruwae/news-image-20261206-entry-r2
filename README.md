# Sunday 6 December 2026 — The World in One Day

![make.fun badge](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/Iruwae/news-image-20261206-entry-r2/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/Iruwae/news-image-20261206-entry-r2/reward.svg)

Entry for the [make.fun bounty news-image-20261206](https://make.fun/bounty/news-image-20261206):
"Sum up 6 December's world news in one image".

## What it is

A broadsheet front page for **Sunday 6 December 2026** — 46 sourced stories
across 10 regions, drawn (not photographed) with PIL and real DejaVu text.

- **3 lead panels with drawn scenes:** the F-16 down near Hormuz, Eisenkot's
  Sunday-night deadline to form an Israeli government, and Gambia voting
  with glass marbles.
- **9 medium stories** with headline, body and source.
- **34 numbered briefs**, every one complete on a single line — nothing
  truncated.
- **6-number stat strip** (8 killed / 59 injured in Ukraine in a day, 26
  killed in the China tunnel fire, 8 workers killed at Reko Diq, Bitcoin
  below $42,000, 227,642 Northern Cyprus voters, Barrow 49.0% in the
  partial Gambia count).
- **DATE CHECK box** stating the date window (5–6 Dec 2026) and that the
  Gambia count is partial (18.9% reported, 03:00 GMT), not the final result.

## How it is built

`draw.py` (Python 3 + PIL) draws the whole 1024×1024 page and writes
`entry.png` (under 1 MiB, deterministic). `main.ts` (Node 22, stdlib only)
copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

```sh
python3 draw.py          # regenerates entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```

## Round 2

Round 1 scored dev 0.976407 (11 won, 1 lost of 12). This rebuild fixes the
readability weaknesses: no truncated briefs, the Gambia stat label reads
"Gambia count, 18.9% reported", and medium-story bodies read complete.
