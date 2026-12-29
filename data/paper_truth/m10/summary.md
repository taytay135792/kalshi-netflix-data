# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-29 19:25 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 219 contracts, P&L $-40.42 (-18.5c per contract), round trips 64%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 8 | 40 | 0.0 | $-19.34 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.213 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.2715 |
| KXTRUTHSOCIAL-27JAN02-B89 | +18 | 0.3209 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0647 |

Open weeks marked to fair: $10.79

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19)
- Posts in the last 30 min: 5
- Feed delay (2-minute poller): 164 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 169 posts: median 5.8 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12151 (latest 2026-12-29 14:23:39.779000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.019 | 0.11 | 0.065 | - | - | 0.11/0.12 | 5 new post(s) in the last 30 min |
| 160+ | 35 | 0.008 | 0.05 | 0.029 | - | - | 0.05/0.06 | 5 new post(s) in the last 30 min |
| 80-99 | 35 | 0.372 | 0.27 | 0.321 | - | - | 0.26/0.27 | 5 new post(s) in the last 30 min |
| 60-79 | 35 | 0.213 | 0.33 | 0.272 | - | - | 0.33/0.34 | 5 new post(s) in the last 30 min |
| 140-159 | 35 | 0.029 | 0.04 | 0.035 | - | - | 0.04/0.05 | 5 new post(s) in the last 30 min |
| 120-139 | 35 | 0.103 | 0.07 | 0.086 | - | - | 0.07/0.08 | 5 new post(s) in the last 30 min |
| 100-119 | 35 | 0.256 | 0.17 | 0.213 | - | - | 0.16/0.17 | 5 new post(s) in the last 30 min |
