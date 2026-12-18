# Your Pillow Texts You at Midnight

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/kampungamanah/pillow-texts-b25/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/kampungamanah/pillow-texts-b25/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

One short funny line: the 12 a.m. text from the thing you sleep on,
finished with a period and kept within 140 characters.

## The angle

The pillow is a clingy partner who has been quietly keeping sleep
data. It counted the tosses, counted the flips to its cold side, and
noted the exact minute its person gave up and searched for help,
while lying on the answer the whole time. The receipts are concrete
(47 tosses, 14 flips, 11:58), the voice is first person and
pillow-only (nobody else knows about the cold side), and the twist
lands on the last words.

## How it runs

`main.py` holds ten original drafts, validates each one against the
gate (UTF-8, 1 to 140 characters, one line, ends with a period), then
scores them on the brief's priorities: a twist held to the final
beat, concrete midnight specifics, pillow-only detail, and a
first-person pillow voice. The winning line is written to
`/output/entry.txt`, read back, and re-checked byte for byte, so the
run proves the exact text a grader will read.

```sh
python3 -P -s main.py
```

The winning entry:

> 12:00 a.m.: 47 tosses, 14 flips to my cold side, and at 11:58 you Googled 'why can't I sleep' while lying on the answer.

## License

MIT. See `LICENSE`.
