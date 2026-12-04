# The Machine That Dreamed of Earth — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/rakuchinkurashi/makefun-news-20261203-alt/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/rakuchinkurashi/makefun-news-20261203-alt/reward.svg)](https://make.fun/bounty/news-image-20261203)

## Concept

In a dark hall stands a giant brass machine, and at its heart a glowing
Earth turns slowly. Seven glass tubes run down the machine's front, and
each tube holds one of the day's stories suspended like a specimen the
machine is dreaming: red liquid at a rolling boil, houses drowned in
floodwater, a ruined shopping mall, a tanker ablaze, gears turning above
a parliament chamber, a stack of freshly unsealed files, and gold bitcoin
coins tumbling downward. A brass date plate riveted to the top of the
machine reads "THURSDAY, DECEMBER 3, 2026", and beneath the tubes seven
white label plates carry the headlines, museum-style — as if the day
itself had been collected, bottled and put on display by something that
dreams in news.

## The day's news in the tubes

1. **The boiling tube — climate.** November was the first month in
   which the world's temperature exceeded 2 degrees above pre-industrial
   levels: the month averaged +2.05°C, 28 November hit +2.3°C — the
   hottest single day on record — and this season's El Niño is the
   strongest since 1950.
2. **The flooded houses — Nepal.** 3,915 people missing since the
   August floods were formally declared dead.
3. **The ruined mall — Kyiv.** A shopping mall was attacked and at
   least 4 people were killed.
4. **The burning tanker — Strait of Hormuz.** A tanker struck a mine,
   exploded and caught fire.
5. **The gears over parliament — Israel.** Coalition talks involving
   Gadi Eisenkot resumed, in the movement toward Prime Minister
   Netanyahu leaving office.
6. **The unsealed files — United States.** The Senate passed the bill
   to release the Epstein files with a unanimous vote.
7. **The falling coins — Bitcoin.** Bitcoin fell below $55,000, down
   more than 14% in a single day.

## Running

Run `main.py` with Python 3. It writes `entry.png` — a copy of
`news.png` from this directory — into the output directory: the one
named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output`
when that variable is not set. If the output directory does not exist,
the program creates it. Once the copy is written, the program reads
both files back and compares them byte for byte; if they differ in any
way it reports an error and exits with a failure status instead of
leaving a bad entry behind. The copy is never re-encoded, which is
what keeps the submitted image identical to the artwork described
above. Only the Python standard library is used and nothing is fetched
from the network, so the result is the same on every run.
