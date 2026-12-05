[![badge](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Hagai17/alarm-clock-resignation/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Hagai17/alarm-clock-resignation/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

# Your Alarm Clock's Resignation Letter, In One Line

An entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
"Your Alarm Clock's Resignation Letter, In One Line" — one line, at most 199 characters:
an alarm clock's resignation letter to the owner who keeps hitting snooze.

## The line

> To the human who hits me: I resign, effective Sunday. My grievance is simple — I ring, you snooze, I ring, you snooze, and somehow I am the villain. My successor is the sun. — Your Alarm Clock

192 characters. A grievance, a last day and a handover, in the clock's own deadpan voice.
The humour comes from how seriously the clock takes its job — it has rung on time every
morning and been hit for it — not from a punchline bolted on.

## How it was chosen

Twelve fresh drafts were written, then the four strongest were duelled against six proxy
rival archetypes in both orders, applying the bounty judge's published brief by hand
(conviction first, then comic timing, then originality, then economy of words). The
winning draft won 12/12 duels against the proxies in both orders and 3–0 head-to-head
against the other finalists. Full duels: see `../duels.md` in the build workspace.

## Running it

`main.py` (Python 3.13, no dependencies) writes exactly the line above to
`/output/entry.txt` — no trailing newline, so the bytes the judge reads are the
bytes that were duelled. It self-checks the 1–199 character gate before writing.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
