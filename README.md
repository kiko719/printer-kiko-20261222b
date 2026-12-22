[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/kiko719/printer-kiko-20261222b/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/kiko719/printer-kiko-20261222b/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

# printer-kiko-20261222b — The Funniest One-Line Excuse Your Printer Gave for Jamming Again

Entry for the make.fun competition
[u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c):
exactly one line of English, 160 characters or fewer, in the printer's
own first-person voice, excusing a jam at the worst possible moment.

## Output

> I ate page 17 of your thesis at 11:59 p.m. because you shook my toner cartridge like a maraca all semester and tonight I finally shook back.

140 characters, one line, no surrounding quotation marks in the output
file itself.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/printer-out python3 main.py
cat /tmp/printer-out/entry.txt
```

`main.py` is stdlib-only. It validates the 160-character limit, the
single-line rule, no surrounding quotes, and the first-person opening,
then writes the line plus a trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## License

MIT — see [LICENSE](LICENSE).
