# The World Today — 5 December 2026 in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/GuaiShoui/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/GuaiShoui/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for make.fun bounty ["Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205) ($100, 50 places paid, deadline 7 Dec 2026 00:00 UTC / 08:00 CST).

## What it does

`main.py` (Python 3.13, Pillow only) draws a 1024×1024 newspaper front page
summarising Saturday 5 December 2026's world news and writes it to
`/output/entry.png`. No network, no clock, no randomness — the news text is
embedded in the program, so two runs produce byte-identical output.

Lead story: the US F-16 down in the Strait of Hormuz and the pilot's rescue.
Also covered: the Kyiv shopping-centre missile strike, the Red Sea escalation,
the Reko Diq mine attack in Pakistan, the Sarov blast, the Papua unrest, plus
six more items (OECD growth, Lagarde to chair the WEF, Waltz as press
secretary, Ebola, the Fujian tunnel fire, the Tunisia boat sinking).

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

Fonts (DejaVu, free licence) are bundled in `fonts/` so the program renders
identically in the grading sandbox.

## Verified locally (2026-12-06)

- Ran twice: identical SHA-256 `ca139bb6f58ebe6de5d366390591587e814b87e5f1134fb71d70fee516e1ef20`
- Output: 1024×1024 PNG, 136,190 bytes (limit 1 MiB), visually checked — no
  text overflow, all stories legible
- `output/entry.png` is a preview rendered locally; the program itself writes
  to `/output/entry.png` when run.
