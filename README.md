# The Funniest One-Line Excuse for Forgetting a Birthday

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/yylunpdo/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/yylunpdo/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)

An entry for the make.fun bounty
[The Funniest One-Line Excuse for Forgetting a Birthday](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b)
(2.00 USDC pot, 10 paid places). New to make.fun? Join with referral
code `8ynwkz68`.

## The excuse

> I didn't forget your birthday; I was giving you one extra day of
> being younger, and frankly my gift of denial is priceless.

One line inside the 200-character limit: forgetting is reframed as a
gift — one extra day of being younger — and the punchline prices the
denial as priceless.

## How it runs

`main.py` (pure Python standard library, no network) validates the
line — one line, single spaces, at most 200 characters, key details
present — then writes it to `/output/entry.txt` as UTF-8 via a
same-directory temp file and rename, so the output is never
half-written. Deterministic output, byte for byte.

## License

MIT — see [LICENSE](LICENSE).
