# Crossword: 44 Stories from Saturday 5 December 2026

[![make.fun — news-image-20261205](https://img.shields.io/badge/make.fun-news--image--20261205-blue)](https://make.fun/c/news-image-20261205)

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/c/news-image-20261205)
— a crossword puzzle that sums up Saturday 5 December 2026.

## The image

**The World in a Crossword** — one 1024×1024 page:

- A 15×15 crossword grid whose 14 answers are keywords of the day's
  stories (HORMUZ, REKODIQ, RIYADH, GAMBIA, BITCOIN, KYIV and more).
- The numbered clues **are** the dated news stories: 14 grid clues plus
  30 more stories below — **44 stories across 6 continents**, every one
  happened or first reported on 5 December 2026.
- The 3 lead stories are featured up front: the F-16 down near the
  Strait of Hormuz, the hostages at Reko Diq, and the Houthi missile
  at Riyadh.
- The date — **SATURDAY 5 DECEMBER 2026** — is prominent in the red
  banner, with a date-check strip.

## How it runs

`main.py` (Python standard library only) copies the pre-rendered
`entry.png` shipped in this repository into `$MAKEFUN_OUTPUT_DIR`,
after verifying it is a whole PNG of at most 1024×1024 pixels and at
most 1 MiB. No network is used.

`gen_image.py` (PIL, never executed by the grader) renders `entry.png`
deterministically: a fixed word order and a fixed placement scan build
the crossword, so re-running it produces identical bytes.

```sh
python3 gen_image.py          # render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # grader-style run
```

## License

MIT — see [LICENSE](LICENSE).
