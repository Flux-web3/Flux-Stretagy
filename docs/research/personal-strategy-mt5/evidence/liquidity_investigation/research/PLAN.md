# Exploratory plan, written before any result of this investigation was seen
Data already used once. Nothing here is a test of a new rule. No threshold is preferred.
Terms: STOP SIDE = untouched lows below a long's entry (highs above a short's). TARGET SIDE = untouched highs above a long's entry (lows below a short's).
Level sets (assumptions): EQ equal pools; SW 20/50 swings; PER previous day/week/month; HTF 4h/daily/weekly swings; SES completed session and overlap highs/lows; OPEN session opens (no direction in the source; counted by the side they lie on); ALL = everything except OPEN.
Bands beyond the stop: 0.25, 0.5, 1, 1.5, 2 R, cumulative; a level between entry and stop counts in every band.
Memory: STORE = as the code keeps it (newest 150 records); FULL = never forgotten, 400 days of history.
Exits: T0 existing (half 3R, half nearest level 10-20R); R3 all at 3R; T1 all at the nearest target-side level at least 0, 1 or 3 R away; T2 half at the nearest level at least 1R away, half at the existing 10-20R level.
Refusals: stop-side level inside a band; target-side level nearer than 1, 2 or 3 R from entry. After a refusal the same setup may signal again (KEEP) or not (DROP).
Method: trades re-sequenced in time order from the RECORDED signals. This is more than deleting rows and less than a rerun: signals, zone use and levels stay as recorded.
Ranges: 95%, weekly blocks, 4,000 draws. With this many comparisons some will look good by chance; the count of ranges above zero is reported.
Attraction check: share of stop-side levels traded through within 24 h and 5 days against a mirrored price at the same distance on the other side of the market price.

## Added after the first distance table, before the affected results were rerun
1. OPEN: the source uses up a session open on its own first candle, so no open is ever untouched. Experimental reading OPEN: live from the candle after the opening candle until price trades through it again.
2. EQC ("clean" equal lows/highs): both swing points still untaken, price of the pool = the outer one, live until traded beyond. EQ stays the source's reading (average price, earlier break between the two lows allowed). The earlier count in section 12 of the results used EQC but was described as the source's reading: wrong description, to be reported.
