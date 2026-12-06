# 5 December 2026 — The World's News in One Image

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/xuqian193/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/xuqian193/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for the [news-image-20261205](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) bounty on [make.fun](https://make.fun): sum up a whole day of world news in a single picture.

## What's in the picture

One dense front page for Saturday 5 December 2026, built from reporting by Reuters, AP, the BBC, CNN, the Wall Street Journal, Al Jazeera and UKMTO. The six stories on it:

- **Firing squad at Fort Hood.** Nidal Hasan, who killed 13 people in 2009, was executed by a 14-soldier firing squad — the first US military execution since 1961, and the first by firing squad since World War II. He was pronounced dead at 1:17 p.m. CST at Fort Hood, less than an hour after the Supreme Court rejected his second emergency request. 55 victims and family members watched. Four soldiers fired live rounds; nine fired blanks; one officer was in charge.
- **Siege at the copper-gold mine.** BLF gunmen stormed the Reko Diq copper-gold mine in Pakistan and took hostages. Nine were killed — one Australian, two South Africans, five Pakistanis and a soldier — before troops killed the seven attackers. (Background not on the image: more than 1,000 workers were evacuated and operations were suspended.)
- **Tanker hit off Fujairah.** UKMTO confirmed four tanker incidents in 36 hours off the UAE; a morning projectile strike set one ablaze — fire out, its crew safe. Iran's claim that five tankers were ablaze in the Strait is unverified.
- **The jet that fell — who fired?** The US now says its F-16 near the Strait may have been shot down by another American fighter jet. Iran blames another US F-16 outright; the cause is still under investigation; the pilot was rescued by a drone boat.
- **Paparo: China fired a weapon from orbit.** US Adm. Samuel Paparo said on Saturday that China has tested a weapon fired from orbit — "The veil on space-based weapons has been removed." The test tried to intercept a missile launched from Earth.
- **Gaza's tents under water.** Gaza authorities say a third storm flooded 11,130 more tents — more than 103,000 tents since 7 November, more than 220,000 people affected — and about 1.4 million people now live in tents.

Three shorter items round the page out: a Houthi missile fired at Riyadh for a third night, which the coalition says it intercepted, and Houthis hitting a Red Sea port pier; Georgia beating Texas 34–17 for a third straight SEC title, Wake Forest upsetting Miami 34–31, and Boston beating Detroit 117–103 in the NBA Cup; and Hezbollah's Qassem declaring a "campaign to defend our existence" as Beirut protests entered a fifth day, with 80+ soldiers and security personnel injured.

## How to run it

The finished image is already in this repository as `entry.png`. `main.py` just delivers it to the folder you point it at — it never redraws the picture.

```bash
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

If you leave `MAKEFUN_OUTPUT_DIR` unset, the image goes to `/output` (the folder is created if it isn't there). After copying, the script hashes both files and refuses to finish quietly unless the copy is byte-for-byte identical to the original; if anything differs, it prints an error and exits non-zero.

## Files

- `entry.png` — the finished image, 1024×1024. Its Pakistan card shows the Reko Diq mine as a daytime open-pit copper mine, with a breached gate and a helicopter overhead.
- `entry-night.png` — backup of the previous `entry.png`: same page, Pakistan card as the night camp scene it replaced (kept for comparison).
- `entry-mine.png` — intermediate variant: same page, Pakistan card as the daytime mine before the gate was strengthened (see OPTIMIZE-20261206.md round 3; the strengthened version is now in `entry.png`).
- `entry-merge.png` — comparison variant: tankers + F-16 merged, MI6 promoted to a main card (see OPTIMIZE-20261206.md; not the submit candidate).
- `main.py` — copies `entry.png` to `MAKEFUN_OUTPUT_DIR` and verifies the copy.
- `render.py` — the script that originally drew the image (kept for reproducibility).
- `NEWS-RESEARCH-20261205.md` — the sourced research notes behind every fact on the page (kept out of the repository by `.gitignore`).
