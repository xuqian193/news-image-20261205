# 5 December 2026 — The World's News in One Image

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/xuqian193/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/xuqian193/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for the [news-image-20261205](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) bounty on [make.fun](https://make.fun): sum up a whole day of world news in a single picture.

## What's in the picture

One dense front page for Saturday 5 December 2026, built from reporting by Reuters, AP, the BBC, CNN, the Wall Street Journal and UKMTO. The six stories on it:

- **Firing squad at Fort Hood.** Nidal Hasan, who killed 13 people in 2009, was executed by a 14-soldier firing squad — the first US military execution since 1961, and the first by firing squad since the Second World War. He was pronounced dead at 1:17 p.m. in Texas, less than an hour after the Supreme Court refused a last emergency plea. 55 survivors and family members watched.
- **Siege at the copper mine.** Gunmen stormed Barrick's Reko Diq mine in Pakistan and took hostages. Eight hostages were killed — one Australian, two South Africans, five Pakistanis — before troops killed all seven attackers and freed more than 1,000 workers. Operations suspended.
- **Tankers burn off Fujairah.** Four tanker incidents in 36 hours off the UAE coast, confirmed by UKMTO; a projectile strike at dawn set one ablaze. Iran's claim that five tankers were ablaze in the Strait is unverified.
- **The jet that fell — who fired?** The US now says its F-16, down near the Strait of Hormuz, may have been shot down by another American fighter. Iran claims the same. The cause is still under investigation; the pilot was rescued by a drone boat.
- **China fired a weapon from orbit.** US Adm. Samuel Paparo said on Saturday that China has tested a weapon fired from an orbiting satellite — "lifting the veil on space warfare". The late-October test tried to intercept a missile launched from Earth.
- **Gaza's tents under water.** Gaza authorities say a third storm flooded 11,130 more tents — 103,000 since November, 220,000 people affected. About 1.4 million people now live in tents.

Three shorter items round the page out: a Houthi missile fired at Riyadh for a third night, which the coalition says it intercepted; Georgia beating Texas 34–17 for a third straight SEC title, Wake Forest upsetting Miami 34–31, and Boston beating Detroit 117–103 in the NBA Cup; and Hezbollah's Qassem declaring an open-ended "campaign to defend our existence" as Beirut protests entered a fifth day.

## How to run it

The finished image is already in this repository as `entry.png`. `main.py` just delivers it to the folder you point it at — it never redraws the picture.

```bash
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

If you leave `MAKEFUN_OUTPUT_DIR` unset, the image goes to `/output` (the folder is created if it isn't there). After copying, the script hashes both files and refuses to finish quietly unless the copy is byte-for-byte identical to the original; if anything differs, it prints an error and exits non-zero.

## Files

- `entry.png` — the finished image, 1024×1024.
- `main.py` — copies `entry.png` to `MAKEFUN_OUTPUT_DIR` and verifies the copy.
- `render.py` — the script that originally drew the image (kept for reproducibility).
- `NEWS-RESEARCH-20261205.md` — the sourced research notes behind every fact on the page (kept out of the repository by `.gitignore`).
