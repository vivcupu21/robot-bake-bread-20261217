# Robot Bake Bread — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/vivcupu21/robot-bake-bread-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/vivcupu21/robot-bake-bread-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github)

Entry for the make.fun bounty
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github).

A tiny, earnest kitchen robot, dusted in flour with flour handprints on its
belly, proudly lifts a hilariously lopsided sourdough loaf overhead — one
side ballooned huge, the other drooping sideways. Caption: "It rose.
Sideways."

## How it works

`main.py` (Python 3, standard library only) validates the stored picture
`entry.jpg` (JPEG, exactly 1024x1024, at most 1 MiB) and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to `/output/entry.png`.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
