# You're Breaking Up, For Real

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/competitions/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/iqbalrebel27/wifi-excuse-1224/rank.svg)](https://make.fun/competitions/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/iqbalrebel27/wifi-excuse-1224/reward.svg)](https://make.fun/competitions/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

Entry for the make.fun bounty "The Funniest One-Line Excuse Your
Wi-Fi Router Gave for Dropping Your Call": a tiny program that
writes one excuse line (at most 160 characters) in the router's
voice.

At 3:12 the owner fake-froze and told Marcus "you're breaking up".
The router does not lie for anyone, so it dropped the call for real.

## Run

```sh
python3 main.py
```

Stdlib only. Writes `entry.txt` to every writable fallback location
(`$MAKEFUN_OUTPUT_DIR/entry.txt`, `/output/entry.txt`,
`output/entry.txt`, `./entry.txt`) and always exits 0.
