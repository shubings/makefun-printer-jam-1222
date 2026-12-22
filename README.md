# Orange-Light Protest — The Printer Explains the Jam

![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)
![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/shubings/makefun-printer-jam-1222/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/shubings/makefun-printer-jam-1222/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

A deterministic, standard-library-only Python entry that writes the
printer's own first-person excuse for jamming again (at most 160
characters) to `entry.txt`: page 47, an orange-light protest, and a
final_FINAL_v9 printed three minutes before the meeting.

## Run

```sh
python3 main.py
```

Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, else
`/output/entry.txt` when `/output` exists, else `./entry.txt`.
No dependencies, no network, no randomness.
