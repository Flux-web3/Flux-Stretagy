# Patch proposal (not applied)

`canonical_rules.patch` would put the rules of the research copy into `pine/liquidity_structure_engine.pine`: 466 lines added, 45 removed. It passes `git apply --check` on the current source. **Nothing has been applied, committed or pushed.**

## What it changes

| Rule | Change |
|---|---|
| S3 | A level can also be taken by one significant close or three closes in a row. A deeper low no longer cancels it |
| S5, S6 | Setup breaks need a close. Leg 2 must close at least 15% beyond leg 1. A close beyond the last high before the grab counts |
| S9 | A pullback of 75% of the whole first leg ends leg 1's zones |
| S10 | Leg 2 supplies the entry under your three conditions |
| E1 | A zone lives from the moment price leaves it, and is used up by the first return. This also repairs the scan that never started |
| E3, E4 | Entry at the block, at the end of the imbalance, or at the middle of a narrow one |
| O1, O2, O3 | Buffer behind the structure. No plan after the stop level has traded. No hidden maximum stop |
| O5 | Zone stop for a countertrend scalp when the 1-minute stop is on the wrong side |

Breaker blocks, liquidity levels, the trend filter and the targets are not touched.

## What you should know before approving

1. **Only one entry timeframe at a time.** The source has three slots. The new code uses slot 1 for the block and slot 2 for the imbalance of the same setup, on the timeframe of slot 1. Slots 2 and 3 would no longer scan their own timeframes.
2. **The VELA version would be too large.** The generated file would have 205,389 characters. The limit is 200,000. It must be made smaller first.
3. **Nine existing tests fail on the patched file.** They look for old lines of text or fixed counts, for example "161 arrays" or the 8-pip cap. They need new expected values in the same change. The static audit reports two of the same counts.
4. **Not compiled in TradingView.** It ran only in PineTS 0.13.1, an offline Pine runtime. There it drew exactly the same labels as the tested research copy in five drawn cases (long, short, leg-2 entry, the 72% case and three closes; up to 120 labels each). The full test suite ran on the research copy, not on the patched file.
5. **For the MT5 EA this patch is not needed.** It only matters if you also want the corrected rules in TradingView.
6. **Gold needs a pip setting.** Set "Pip size override" to 0.1, otherwise the buffer counts in ticks.
7. **Several numbers are assumptions.** See `3_OPEN_QUESTIONS.md`.

## If you approve later

Apply the patch, update the nine tests and the documents, shrink and rebuild the generated TradingView and VELA files, then compile in TradingView. Each step can be approved separately.
