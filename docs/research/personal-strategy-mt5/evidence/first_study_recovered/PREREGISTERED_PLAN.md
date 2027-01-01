# Evaluation plan, written before any FXCM result was computed (2026-12-31)
Data: FXCM m1 bid/ask, EURUSD GBPUSD USDJPY, 2021-2025. Signals from mid prices; fills on bid/ask.
Primary: EURUSD+GBPUSD+USDJPY pooled, 15m chart, 1m scanner, interpretation "post", all source defaults.
Secondary: "leave" interpretation; EURUSD 5m and 60m charts; crypto 2025 (exploratory, already seen).
Periods: development 2021-2023, validation 2024, out-of-sample 2025. No parameter is tuned anywhere.
A. Signal test, no trade management: after a fill, how often does price reach kR (k=1,2,3,5,10) before -1R, versus
   the 1/(1+k) expected of a driftless market and versus random entries with the same direction, stop size and hour of day.
B. Execution sensitivity (none is the owner's rule): expiry 1h/4h/24h/72h; exits: all at 3R, half at 3R + rest at final,
   all at final target, half at 3R then stop to entry. Commission 0.7 pip round trip + 0.2 pip slippage, on top of real spread; doubled as stress.
Gate (from the previous report): >=200 OOS trades, PF>=1.25, lower 95% expectancy bound >0, positive at double cost.

## Amendment 1 (2026-12-31, before any FXCM performance figure was computed; only event counts had been seen)
- Crossed or zero quotes: never floored to zero spread. Primary = rebuilt around mid with the median valid spread for that symbol/year/UTC hour.
  Sensitivities: raw quotes, and crossed bars barred from filling entries or targets.
- Order already beyond its stop at placement: rejected, not booked. Limit through the market: fills at the available quote.
- Stops: worse of stop price minus slippage, or the bar open when it gapped. Within a session FXCM joins bars (open = previous close), so slippage is an assumption.
- Baseline cost: observed spread + 0.7 pip commission round trip + 0.2 pip stop slippage. Conservative: + 0.3 pip spread mark-up, 1.0 pip stop slippage, 0.5 pip per night held.
- "stop breached before signal" plans are reported separately, and with those plans removed.
- Uncertainty: bootstrap over calendar weeks (all symbols together), because trades cluster.
- Parameter sensitivity and ablations: EURUSD 2021-2023 only.
- Exposure disclosure: 2025 was seen earlier on EURUSDT/BTC/ETH proxies with no tuning; FXCM 2025 is unseen at this point.
