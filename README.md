# news-image-20261205

A front-page-style image summing up the world news of Saturday 5 December 2026 in one picture: a US F-16 down near the Strait of Hormuz with its pilot rescued by a drone boat, Bitcoin sliding below $50,000 to about $43,000 on AI encryption fears, a small plane dropping pro-democracy leaflets over Havana, militants seizing foreign hostages at Barrick's Reko Diq copper mine in Balochistan, and Nvidia missing its 10-Q deadline while admitting "material weaknesses" in its financial controls. `entry.png` (1024×1024) is drawn by `render.py` (Python/PIL, flat shapes and DejaVu fonts, no network, no external images); `main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Node 22, standard library only; repeated runs write identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
