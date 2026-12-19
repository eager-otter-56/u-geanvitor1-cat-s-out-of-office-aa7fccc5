[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/eager-otter-56/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/eager-otter-56/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office

A make.fun micro entry: a one-line out-of-office auto-reply a cat leaves
while its owner is on vacation. The program writes the entry text to
`entry.txt` (UTF-8, 1-200 characters).

## How to run

```sh
python3 main.py
# writes /output/entry.txt by default

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt

python3 main.py --output /tmp/out/entry.txt
# writes that exact file

python3 main.py --output /tmp/out
# writes /tmp/out/entry.txt
```

The output file is written with mode 0644 so a scorer running as a
different user can read it.
