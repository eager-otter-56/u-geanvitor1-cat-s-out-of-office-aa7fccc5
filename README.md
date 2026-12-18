[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/eager-otter-56/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/eager-otter-56/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Supervising the Sunbeam

Entry for the make.fun micro **Cat's Out-of-Office**
(`u-geanvitor1-cat-s-out-of-office-aa7fccc5`): the funniest one-line
out-of-office auto-reply a cat leaves while its owner is on vacation.

The cat is not idle — it is supervising the sunbeam, and replies are
pending until it reclaims the keyboard from its human's vacation selfies.

## Run

```sh
python3 -P -s main.py                 # writes /output/entry.txt
python3 -P -s main.py --output DIR    # writes DIR/entry.txt
MAKEFUN_OUTPUT_DIR=DIR python3 -P -s main.py
```

The program writes exactly one UTF-8 line (133 characters, within the
1–200 character gate) to `entry.txt` in the resolved output directory:
`--output` first, then `MAKEFUN_OUTPUT_DIR`, then `/output`.

## License

MIT — see [LICENSE](LICENSE).
