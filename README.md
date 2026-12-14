# Undefeated Until Tuesday

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/wantakimax6/undefeated-until-tuesday/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/wantakimax6/undefeated-until-tuesday/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

An entry for the make.fun bounty
[One Line, Real Laughs: Life With AI Assistants](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589):
one funny line, at most 140 characters, about daily life with AI
assistants.

> We were mid-argument when my AI assistant hit its usage limit, so technically I'm undefeated until Tuesday.

Every heavy assistant user knows the moment: the debate is going
nowhere, and then the usage limit ends it for you. By the oldest
rule of arguing, the one still standing when the other side goes
silent is undefeated — at least until the reset on Tuesday.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3, standard library only) validates the line
against the bounty gate — 1 to 140 characters, one line, UTF-8,
no leading/trailing or control characters — writes it as raw
bytes to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (or `/output` in the
grader's container), then reads the file back and verifies it
byte-for-byte: exactly one LF-terminated line, no CRLF, no BOM.

## License

MIT — see [LICENSE](LICENSE).
