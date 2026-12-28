# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-28 22:03 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 180 contracts, P&L $17.50 (9.7c per contract), round trips 50%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 15 | 65 | 0.769 | $-12.00 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | -6 | 0.1179 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.4012 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2653 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1553 |

Open weeks marked to fair: $-0.71

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 159 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 159 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12141 (latest 2026-12-28 16:48:44.030000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 25 | 0.181 | 0.13 | 0.155 | - | - | 0.13/0.14 | 1 new post(s) in the last 30 min |
| 160+ | 25 | 0.000 | 0.05 | 0.025 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 80-99 | 25 | 0.271 | 0.26 | 0.265 | - | - | 0.26/0.27 | 1 new post(s) in the last 30 min |
| 60-79 | 25 | 0.472 | 0.33 | 0.401 | - | - | 0.32/0.33 | 1 new post(s) in the last 30 min |
| 140-159 | 25 | 0.001 | 0.04 | 0.021 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 25 | 0.009 | 0.07 | 0.040 | - | - | 0.07/0.08 | 1 new post(s) in the last 30 min |
| 100-119 | 25 | 0.066 | 0.17 | 0.118 | - | - | 0.17/0.18 | 1 new post(s) in the last 30 min |
