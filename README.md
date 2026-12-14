# Undefeated Until Tuesday

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/wantakimax6/undefeated-until-tuesday/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/wantakimax6/undefeated-until-tuesday/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Submission for the make.fun bounty
[One Line, Real Laughs: Life With AI Assistants](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589),
which asks for a single original joke of at most 140 characters
about living with an AI assistant. Mine is 107 characters:

> We were mid-argument when my AI assistant hit its usage limit, so technically I'm undefeated until Tuesday.

The premise: nobody actually wins an argument with an assistant —
the session just runs out. Whoever is still typing when the limit
lands gets to claim the win, and the claim conveniently expires
when the quota resets.

## How it works

`main.py` needs nothing beyond Python 3's standard library. Before
writing anything, it checks the line against the bounty rules:
length between 1 and 140 characters, exactly one line, plain
printable ASCII (so character and byte counts agree), single
ordinary spaces only, no control or look-alike characters, one
sentence ending in terminal punctuation, no repeated word, and the
four phrases the joke depends on — the argument, the usage limit,
the undefeated claim, and Tuesday — all present in that order.

It then writes the line as raw UTF-8 bytes plus one trailing
newline to `entry.txt` inside the directory named by
`MAKEFUN_OUTPUT_DIR`, defaulting to `/output` where the grader
looks. Finally it reads the file back and compares it byte for
byte with what should be there, so a stray carriage return, BOM,
or extra blank line fails loudly instead of shipping.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Expected output: the one line above, followed by a newline, and a
short confirmation naming the file that was written.

## License

MIT — see [LICENSE](LICENSE).
