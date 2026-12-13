# makefun-human-review-1213

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/theo1603/makefun-human-review-1213/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/theo1603/makefun-human-review-1213/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A single-sentence product review of being a human, star rating included, in 142 characters:

> ★★★☆☆ No tutorial, battery dies by 3pm, knees creak like haunted stairs, and the main quest is deciding what's for dinner every night forever.

## Run

```sh
python3 main.py
```

This writes the review followed by a newline to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable. The script uses only the Python standard library, makes no network calls, validates the one-line / 180-character limit, and verifies the written file byte-for-byte on readback.
