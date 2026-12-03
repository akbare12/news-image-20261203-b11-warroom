# WAR ROOM — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/akbare12/news-image-20261203-b11-warroom/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/akbare12/news-image-20261203-b11-warroom/reward.svg)](https://make.fun/bounty/news-image-20261203)

A dark war-room front page summing up the world news of Thursday
3 December 2026 in one 1024×1024 image: 44 numbered stories across
6 continents, three lead cards (Hormuz, Kyiv, Nepal), four columns of
briefs, and a DATE CHECK box confirming every story was first
reported on 3 December 2026.

`gen.py` renders `entry.png` at build time; `main.py` (stdlib only)
copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` when graded. Lead order
is shuffled (Hormuz, Kyiv, Nepal) and the dark war-room palette keeps
the page visually distinct from lighter front pages of the day.
