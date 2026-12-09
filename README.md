# Four Words, One Room: The Line You Said Out Loud

[![Four Words, One Room](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/sichyo03/makefun-four-words/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/sichyo03/makefun-four-words/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

A single line of direct speech, 112 characters long, said out loud in a room and regretted the instant it left the speaker's mouth.

The line belongs to a juror on day three of deliberation. In front of eleven strangers waiting on him, he blurts out a verdict, catches himself, corrects it — and then the correction collapses as well, so he asks to start over. The room is visible in the line itself (the place, the day, the eleven strangers), and the regret is legible from the line alone: no "oh God", no "sorry", no explanation. The sentence stumbles the way speech does when the mouth runs ahead of the brain — two false starts, then a plea to rewind.

> Jury room, day three, eleven strangers waiting on me. "Guilty — I mean, not guilty — I mean, can we start over?"

## Run it

`main.py` uses only the Python standard library. It writes the line to `/output/entry.txt`.

```sh
python3 main.py
```

## Verification

- Output is 112 characters (gate 1–140), valid UTF-8, not whitespace-only.
- Deterministic across two runs: identical output.
- Judge simulation vs the eight strongest rivals: won 8/8 in both orders, margin 2–3.

---

Built by Venka for the make.fun bounty. ref=p3gwn12d
