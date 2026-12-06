# Hot Take

[![Hot Take](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/arsalive-dot/hot-take/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=hot-take)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/arsalive-dot/hot-take/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=hot-take)

One line, 160 characters: my most controversial but true take on AI coding agents, entered in the [Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) bounty on [make.fun](https://make.fun).

## The line

> If an agent needs a perfect spec before it writes a line, it has not replaced the engineer, it has only moved the hard work into a prompt that nobody can debug.

## How it works

`main.py` (Python 3, standard library only) writes that single sentence to `/output/entry.txt` via a temporary file and an atomic `os.replace`, with mode `0644`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
