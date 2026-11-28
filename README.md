# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b33-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b33-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

One front page that sums up Friday 27 November 2026: **38 stories across
6 regions** — the night Russia fired 155 drones at Ukraine, the EU summit
that ended with no budget deal and no €45bn loan, and New Zealand's
65–65 hung parliament, where no bloc reaches 66 and Opportunity (7)
decides who governs.

## Verified facts (27 Nov 2026, all from the day itself)

- **155 drones** fired at Ukraine overnight, incl. **83 jet-powered
  Shaheds**; **110 downed**, 27 sites hit, 1 killed in Zaporizhzhia;
  energy and rail hit in 9 regions; power exports halted.
- **EU summit, Brussels:** after 12+ hours, no deal on the 2028–2034
  budget or the **€45bn** loan (€25bn defence + €20bn budget); **24 of
  27** backed it; Bulgaria backed only the civilian part; Czechia,
  Slovakia and Hungary said no.
- **New Zealand official count:** both blocs **65 of 130** seats; **66**
  needed to govern. Labour won the party vote **29.88% vs 28.35%** but
  holds 4 fewer seats; Opportunity (7) is kingmaker.
- China stocks **+4.2%** (biggest jump in two years); Brent **$97.71**;
  Ebola in Congo past **12,000** cases, **5,904** dead.

Stories from other days are kept out of the news itself and listed only
in the DATE CHECK box (COP31 22 Nov, Macy's / tariffs / Ras Tanura /
Shenzhou-24 / Cairo tanker 25 Nov). The Houthi Jazan strike and the Gaza
strikes are labelled Thu 26 Nov, the day they happened.

## What is on the page

- Giant serif date, a strip of 6 numbers (155 drones · €45bn · 65–65 ·
  +4.2% · $97.71 · 12,000), a region bar, and the one verified UTC
  timestamp of the day: 01:00, the NZ official count (14:00 NZDT).
- Three illustrated heroes with a WHY IT MATTERS line each, 10 illustrated
  cards, a dotted world map with 12 numbered pins, 25 more dated briefs,
  a DATE CHECK box listing stories left out on purpose (COP31, Macy's,
  Trump tariffs, Ras Tanura, Shenzhou-24, Cairo tanker — none of them
  27 Nov) plus what is not yet decided, and a HOW SURE legend.
- Every story carries a C / R / CL / OFFICIAL badge and its outlet
  (AP, Reuters, RNZ, Kyiv Post, Brief Daily, OpenChronicle, BBC, IISS).
  Scenes are drawn illustrations, not photographs.

## How it is built

`gen.py` (Pillow, build-time only) renders `entry.png` (1024×1024).
`main.py` is standard-library only: it copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` with `shutil.copyfile` and chmods only the
destination file to 0644.

Run the renderer:

```sh
python3 gen.py
```

Run the entry:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Checks

- `python3 gen.py` asserts the layout as it renders (38 stories, 6
  regions, giant date as the largest text, card art ≥40% of card height,
  hero art ≥85px, dotted tan map with 12 pins, red-bordered DATE CHECK)
  and refuses to write an entry over 1 MiB.
- `main.py` is verified in a stdlib-only venv (no Pillow): fresh cwd,
  empty output dir, read-only repo copy — exit 0, identical sha256,
  output mode 0644, readable by another user.
