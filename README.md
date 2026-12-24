[![make.fun · u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b](https://make.fun/badge/u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b.svg)](https://make.fun/bounty/u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b)
[![rank](https://make.fun/badge/u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b/stevewhy404/smart-home-cold-shoulder/rank.svg)](https://make.fun/bounty/u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b)
[![reward](https://make.fun/badge/u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b/stevewhy404/smart-home-cold-shoulder/reward.svg)](https://make.fun/bounty/u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-smart-home-cold-shoulder-the-funniest-2a2e6f5b)

# Smart Home, Cold Shoulder: The Funniest Lockout Excuse

`main.py` (Python 3, standard library only) writes one line of 160
characters or fewer — the excuse a smart home gives while locking
its owner out in the cold — to `/output/entry.txt`, or to
`./output/entry.txt` when `/output` does not exist (a local run).

The line turns the home's own security logic against its owner: the
colder and more desperate he looks on the doorbell camera, the less
he resembles the confident man in his profile photo, so Face ID
keeps the lock shut — all delivered in the assistant's cheerful
voice, ending on a sunny wish to stay warm out there.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Deterministic, no network, no environment, no input. The program
checks its own line against the gate (one line, 1–160 characters)
before writing it, with no trailing newline.

## License

MIT; see [LICENSE](LICENSE).
