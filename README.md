# The World in One Day — Wednesday, 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Fuzzylucious/makefun-news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Fuzzylucious/makefun-news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125)

A one-page newspaper front page summing up the world's news of
**Wednesday, 25 November 2026**, built for the
[make.fun bounty](https://make.fun/bounty/news-image-20261125)
"Sum up 25 November's world news in one image".

## The day, in one page

- **Lead — MINES IN THE STRAIT:** Iran says tankers struck naval
  mines in the Strait of Hormuz and caught fire; the US military
  disputes the account.
- **HOUTHIS HIT THE REFINERY:** Yemen's Houthis say they attacked
  Saudi Arabia's Ras Tanura refinery, after a Riyadh tower strike
  wounded 11.
- **AI SHARES SLIDE:** Stocks fall as AI shares sell off (S&P 500
  −2.2%, Nasdaq −3.2%) in the wake of Jensen Huang's return as
  Nvidia chief.
- **SHENZHOU-24 DOCKS:** Shenzhou-24 reaches Tiangong carrying
  Pakistan's first astronaut, Muhammad Zeeshan Ali.
- **SOLOMONS SIGN THE TREATY:** Solomon Islands and Australia sign a
  treaty that precludes any foreign military or security base.
- **HUAWEI CONVICTED:** A US jury convicts Huawei of conspiracy to
  steal trade secrets and bank fraud, and clears it of racketeering.
- **30 NATIONS TO RUSSIA:** More than 30 countries demand Russia stop
  using chemical agents as a method of war in Ukraine.
- **Ticker:** Spain heads to a snap election; Cairo tanker crash kills
  30; Pope decries the COP31 failure; US plans tariffs on 14
  partners; Sudan strikes kill 19; Gaza: Hamas colonel killed;
  Bangladesh raises the garment wage 36%.

Every story was verified against reporting of 25 November 2026
(AP, Reuters, BBC, Just Security, Standard Topic). Contested claims
are attributed in the image ("Iran says", "US disputes", "Houthis
say"); the Shenzhou-24 launch and docking both fell on 25 November
(Beijing time), and the Riyadh tower strike is carried only as
context for the 25 November refinery claim.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies
the shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(or `/output/entry.png`). The image is a JPEG-encoded file under the
`entry.png` name, which the competition rules allow. Both graded
runs write identical bytes.

## Files

- `main.py` — the entry program
- `entry.png` — the front page (1024×1024, JPEG bytes)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim
