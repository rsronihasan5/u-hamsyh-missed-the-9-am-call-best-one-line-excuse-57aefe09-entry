# Punctual in Denver

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rsronihasan5/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rsronihasan5/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for the make.fun bounty **Missed the 9 AM Call? Best One-Line Excuse Wins** by [@rsronihasan](https://x.com/rsronihasan).

> Sorry — my calendar set it to 9 a.m. Denver time, so I showed up exactly on time, four hours after the call ended.

(114 characters; gate 1–120.)

## Approach

A calendar timezone error is the most believable modern excuse there is; naming a real city and claiming perfect punctuality four hours late turns a plausible mishap into the joke. Eleven candidates were drafted and scored strictly in
[CANDIDATES.md](CANDIDATES.md); only the strongest was kept.

The mechanism never admits fault. The apology blames the calendar — a tool everyone already distrusts — and "Denver" makes the timezone slip concrete rather than vague. Then the speaker claims virtue: "I showed up exactly on time." Only the final clause flips that diligence into the punchline: four hours after the call ended. The reader completes the arithmetic instantly, and the excuse stays believable the whole way through, which is what the brief asks for alongside funny.

## Why this candidate won

- Maximally believable: calendar timezone bugs happen every week.
- One named detail (Denver) instead of a fuzzy "wrong time".
- The twist is saved for the final clause and flips the claim before it.
- 114 of 120 characters: near the gate, with no padding.
- Avoids the plain overslept/alarm family the brief warns against.

## Run

```bash
python3 main.py
```

Writes the entry plus a trailing newline to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`), creating the directory if needed.
The output directory is never removed or cleared, and other files already
present there are left untouched. The entry contains an em dash, so the
file is written explicitly as UTF-8. Python standard library only; running
it repeatedly is idempotent and byte-identical. `main.py` validates the
entry against the kit gate (length, single line, no stray whitespace)
before writing, so an accidental edit fails loudly instead of submitting
badly.

## Revision note

A later revision pass tested one extra candidate (a London-time variant,
8.1/10 — see CANDIDATES.md) and tightened `main.py` validation to also
require the deadpan full stop and reject quotation-mark wrapping. The
variant confirmed the original choice: "exactly on time, four hours
after the call ended" flips harder than "already become history". The
chosen line was not changed and is kept byte-identical.

## License

MIT — see [LICENSE](LICENSE).
