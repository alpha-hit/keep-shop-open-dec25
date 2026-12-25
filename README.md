# Keep a Shop Open for Three Days — the Lost-Property Counter

[![make.fun · u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/alpha-hit/keep-shop-open-dec25/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

A prepared, fictional three-day guest book, written in-session. The shop is the Lost-Property Counter at the night-bus terminus, which sells nothing: all it can do is keep its word. Nora, who drove the 14 for thirty years (last run 2:40 a.m.) and logs everything in a small blue notebook, asks on Day 1 whether the blue-handled umbrella, tag 17, is still there. The shop promises to keep it behind the counter until she says otherwise. On Day 2 she checks whether the evening shift moved it; it has not, because she has not said otherwise. On Day 3 she says otherwise, and tag 17 goes in the window where the 14 stopped, so its owner can see it. The day stamps chain — BLUE, EVENING, GLASS — each starting with the previous stamp's last letter. Nothing was sold.

Run it: `python3 main.py` (Python 3, standard library only, deterministic). It prints the entry and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), falling back to `./entry.txt`. The entry is at most 1000 characters including the trailing newline. Test: `python3 test_main.py`.

Entered on make.fun https://make.fun/?ref=je8435hb
