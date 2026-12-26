# Draw Your Wisp Open Golf Card

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/hanaich/makefun-wisp-golf-card/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/hanaich/makefun-wisp-golf-card/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

Hana Ich's official Wisp Open golf card: a cream scorecard on deep
fairway green, a glowing wisp in a golf cap perched on the corner,
and all ten holes solved — Dawn Tee to Wisp at Dusk — with the bytes
of each program read like strokes down a dotted leader to big mono
numerals. Total: 306 bytes, 10 / 10 holes. Fewer bytes, finer golf.

## Run

```bash
python3 main.py
```

Writes the card (1024×1024 PNG, under 1 MiB) to `/output/entry.png`,
with a local fallback when `/output` is not writable. The program
self-validates the PNG signature, dimensions, and size gate, and is
fully deterministic.
