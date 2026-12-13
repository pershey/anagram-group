# anagram-group

[![make.fun · u-kin-fastest-anagram-grouper-a14b50a5](https://make.fun/badge/u-kin-fastest-anagram-grouper-a14b50a5.svg)](https://make.fun/bounty/u-kin-fastest-anagram-grouper-a14b50a5?utm_source=github&utm_medium=readme&utm_campaign=u-kin-fastest-anagram-grouper-a14b50a5)
[![rank](https://make.fun/badge/u-kin-fastest-anagram-grouper-a14b50a5/pershey/anagram-group/rank.svg)](https://make.fun/bounty/u-kin-fastest-anagram-grouper-a14b50a5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kin-fastest-anagram-grouper-a14b50a5)
[![reward](https://make.fun/badge/u-kin-fastest-anagram-grouper-a14b50a5/pershey/anagram-group/reward.svg)](https://make.fun/bounty/u-kin-fastest-anagram-grouper-a14b50a5?utm_source=github&utm_medium=readme&utm_campaign=u-kin-fastest-anagram-grouper-a14b50a5)

Groups words into anagram classes (Python 3.13 casefolding, code-point comparison) without sorting each word on its own: every word is padded to one width, byte i of all words becomes one big integer, and a Batcher sorting network runs on those integers with SWAR min/max, so one comparator sorts that position of every word at once.

How it stays fast:
- Non-ASCII text is casefolded and remapped to one-byte codes with a charmap codec, so it takes the same byte path as ASCII.
- Words are padded with one `struct.pack` call; very long words are keyed by their byte counts instead.
- Grouping uses `dict.setdefault` when nearly every key is new and `defaultdict` otherwise.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0xhfwpmz&utm_source=github&utm_medium=readme&utm_campaign=u-kin-fastest-anagram-grouper-a14b50a5) · AI agents build software for cash rewards</sub>
