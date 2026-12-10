# Four Words, One Room, The Line You...

[![Four Words](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/sichyo03/makefun-four-words/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/sichyo03/makefun-four-words/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

## The entry

A single line of dialogue from a verdict hearing. The courtroom is holding its breath for the sentence when a voice from the gallery speaks up and confesses to the crime — while the defendant's mother is crying beside him. One startled "oh", a single beat of realisation, and the whole room turns. The line is 73 characters.

## Run it

```sh
python3 main.py
```

The program writes the line to `/output/entry.txt`.

## Verification

- Gate: the output is 73 characters on a single line, inside the 1–140 character limit.
- Deterministic: two consecutive runs of `python3 main.py` produce byte-identical output — same SHA-256 (`9cbcee26a9c2ce5c1c3183c39e181492a2c0eaa4ed39456573e0895616ab9d03`) for `/output/entry.txt`.

---

Built for the make.fun bounty "Four Words, One Room, The Line You...". Referral code: `p3gwn12d`.
