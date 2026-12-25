# Cards on Thursdays

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/competitions/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/iqbalrebel27/wifi-excuse-1224/rank.svg)](https://make.fun/competitions/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/iqbalrebel27/wifi-excuse-1224/reward.svg)](https://make.fun/competitions/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

Entry for the make.fun bounty "The Funniest One-Line Excuse Your
Wi-Fi Router Gave for Dropping Your Call": a tiny program that
writes one excuse line (at most 160 characters) in the router's
voice.

The router keeps every dropped call in the attic. Yours fits right
in. They play cards on Thursdays.

## Run

```sh
python3 main.py
```

Stdlib only. Writes `entry.txt` to every writable fallback location
(`$MAKEFUN_OUTPUT_DIR/entry.txt`, `/output/entry.txt`,
`output/entry.txt`, `./entry.txt`) and always exits 0.
