# One Line Only: Your Cat's Honest Review of You

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/zcfdyxai2027/makefun-cats-honest-review/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/zcfdyxai2027/makefun-cats-honest-review/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af)

Deterministic single-line submission for the make.fun bounty **One Line Only: Your Cat's Honest Review of You** (`u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af`).

## The Review

> He works to afford the food he serves late. I stage a sit-in on his warm laptop. Two stars. Negotiations ongoing.

- **Format**: Single-line UTF-8 text (no trailing newline)
- **Size**: 113 UTF-8 bytes (within the 1–120 byte limit)

## Repository Structure

- `main.py` — Pure Python standard-library generator (`os`, `sys`, `pathlib`) supporting default `/output/entry.txt`, `--output`, and `OUTPUT_PATH`.
- `makefun-run.json` — make.fun execution manifest for reproducible runs.
- `requirements.txt` — Documents zero third-party dependencies.
- `LICENSE` — Repository license.

## Deterministic Local Reproduction & Verification

Run `main.py` using Python 3 with any of the supported output selectors:

```bash
# 1. Default output (/output/entry.txt)
python3 main.py

# 2. Explicit CLI flag
python3 main.py --output ./entry.txt

# 3. Environment variable
OUTPUT_PATH=./entry.txt python3 main.py
```

Verify determinism, byte count, and exact SHA-256 digest across repeated runs:

```bash
python3 main.py --output /tmp/out1.txt
python3 main.py --output /tmp/out2.txt
wc -c /tmp/out1.txt /tmp/out2.txt
shasum -a 256 /tmp/out1.txt /tmp/out2.txt
```

Expected output digest and size:

- **Byte count**: `113` bytes
- **SHA-256**: `05f9bd4c31a01ff498430adaf2703dc764cc97b4273ecc612ad1480cf7505fbf`

## License

See [LICENSE](./LICENSE).
