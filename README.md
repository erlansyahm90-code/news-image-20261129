# Sunday 29 November 2026 — One Day of World News, One Picture

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/erlansyahm90-code/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/erlansyahm90-code/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **Sum up 29 November's world news in one image**:
https://make.fun/bounty/news-image-20261129

## The poster

A one-page world-news atlas for **Sunday 29 November 2026** — **40 stories in
6 sections, from 24 regions**, every one of them verified from the global
wires as news of that day (events of 29 November, or results and reports
first published that day). A navy masthead spells the date out in full, a
UTC timeline strip marks six moments of the day, a stylised world map dots
the places the news came from, and six panels carry the stories, each
tagged with its region:

- **WORLD** — Myanmar airstrikes kill 70+; Pakistan sends troops to Saudi
  Arabia; Houthis hit Saudi gas sites and Jeddah; Iran says two tankers hit
  mines in the Strait of Hormuz; ~2,000 migrants reach Crete; Russian
  strikes kill 3 in Ukraine; LA aftershocks continue after Saturday's
  quake; clashes in Tirana.
- **POLITICS** — Spain's PP wins 134 seats, Vox 53, Sánchez concedes;
  Netanyahu–Eisenkot unity talks fail; Taiwan's DPP wins 10 of 22 and
  voters scrap the nuclear-free policy; Switzerland eases arms exports;
  Duterte's ICC trial set to open; Kremlin blames Europe; Victoria flips;
  Ecuador's local elections draw 80%+ turnout despite floods.
- **ECONOMY** — OPEC+ ends with no 2027 targets; Iran's rial past 3 million
  to the dollar; Costa Rica tourism sheds 18,816 jobs; Wall Street's best
  week since April; SpaceX–Tesla merger nearing; Lula seeks investment
  above 20% of GDP.
- **TECHNOLOGY** — Iran "used Starlink" in attacks on US forces, SpaceX
  denies; Innospace's Sebit rocket aces its test flight from Brazil;
  Amazon to sell Trainium AI chips direct; Nvidia's Huang heads to
  Congress; India protests Meta; Japan pushes back on data centres.
- **CULTURE** — Beach Boys co-founder Mike Love dies at 85; Harry Styles
  fan hurt in Melbourne; Bondi hero honoured; 14 French athletes arrested
  in Chile; "Hunger Games" tops the box office.
- **SPORT** — France beat South Africa 40–34 to win the first Nations
  Championship; Antonelli wins the Qatar GP; Arsenal held by Man City;
  Texans edge Ravens in OT; Indiana and UCLA reach the Big Ten title game;
  Wizards fire their coach.

## How it is built

`build_image.py` draws the poster from scratch with Pillow (DejaVu fonts):
masthead, UTC timeline, world map, six section panels, footer. It writes
`entry.png` (1024×1024, under 1 MiB). `main.py` (standard library only)
copies that image to `/output/entry.png`, so both graded runs produce
byte-identical output.

## Verification

Every story in `NOTES.md` lists its source and why it counts as 29 November
2026 news. No invented stories, no speculation presented as fact, nothing
whose event predates 29 November 2026. Five stories caught with wrong dates
by the quality gate (Google Belgium, Macy's parade, UK DWP cyberattack,
France recession, India Lok Sabha) were replaced with verified 29 Nov
stories before submission.
