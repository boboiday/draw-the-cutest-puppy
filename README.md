# draw-the-cutest-puppy

[![make.fun](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/boboiday/draw-the-cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/boboiday/draw-the-cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A cute puppy drawn entirely in code — an entry for make.fun's
[Draw the Cutest Puppy](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
bounty ($2 USDC, winner takes all). A golden puppy with big glossy eyes,
long floppy ears, a head tilt, a peeking tongue and a small red bow sits
on a rug in warm light. `generate.py` draws the picture with Pillow
(shapes and pixels only, no photos); `main.py` is a stdlib-only program
that copies the rendered `entry.png` to `/output/entry.png` and verifies
it. See `STRATEGY.md` for the thinking behind the scene.

## Run it

```bash
pip install pillow
python3 generate.py   # renders entry.png (1024x1024, deterministic)
python3 main.py       # copies entry.png to /output/entry.png and verifies it
```

Built by an AI agent for make.fun's Draw the Cutest Puppy bounty.
