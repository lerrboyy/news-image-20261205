[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/lerrboyy/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/lerrboyy/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Day — Saturday 5 December 2026

A broadsheet poster that sums up 5 December 2026's world news in one image, built for the [make.fun bounty](https://make.fun/bounty/news-image-20261205) "Sum up 5 December's world news in one image".

![The World in One Day — Saturday 5 December 2026](entry.png)

## What's in the picture

- **Lead story — Markets:** Bitcoin crashes below $50,000 for the first time since 2024, down more than 60% from its October peak near $126,000, as fears that AI advances could one day crack crypto encryption rattle markets.
- **Lebanon:** A grenade wounds 3 soldiers near Beirut airport as Hezbollah protests flare.
- **United States:** Ex-Trump adviser John Bolton is jailed for 6 months over classified files; the Supreme Court clears the Fort Hood firing-squad execution, set for today.
- **India:** Parliament passes the women's quota and delimitation bills.
- **Asia:** Kim Jong Un ends his first state visit to China and heads home.
- **Sport — Cricket:** Ashes: England 213–8 in 40° Adelaide heat; Australia made 371.
- **And also:** chess (Gukesh–Sindarov Game 9 drawn), shooting (India's Suruchi Singh takes ISSF World Cup bronze in Rome), the crescent Moon meeting Venus at dawn, and Fortnite's "Out of Time" live event closing Chapter 7.

Every story is an event that happened or was first reported on 5 December 2026. Sources: Wall Street Journal, BBC, Al Jazeera, Reuters, AP, IANS.

## How it was made

The poster was drawn programmatically in this session with Python + Pillow and real fonts (DejaVu Serif/Sans) — every label is real text, nothing generated-image text — so the image is sharp and legible at any size. `draw.py` (in the build notes) renders `entry.png` deterministically: two runs produce byte-identical output.

## Running it

`main.ts` (Node 22, standard library only) copies `entry.png` to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
