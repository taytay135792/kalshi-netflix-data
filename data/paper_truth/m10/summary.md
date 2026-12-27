# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-27 16:00 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 219 contracts, P&L $-40.42 (-18.5c per contract), round trips 64%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 8 | 40 | 0.0 | $-19.34 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

None.

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 134 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 134 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12116 (latest 2026-12-26 21:12:12.779000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 0 | 0.120 | 0.32 | 0.220 | 0.14 | 0.34 | 0.33/0.34 |  |
| 160+ | 0 | 0.012 | 0.06 | 0.036 | - | 0.11 | 0.04/0.06 |  |
| 80-99 | 0 | 0.292 | 0.25 | 0.271 | 0.20 | 0.35 | 0.18/0.23 |  |
| 60-79 | 0 | 0.265 | 0.24 | 0.252 | 0.18 | 0.33 | 0.21/0.29 |  |
| 140-159 | 0 | 0.031 | 0.06 | 0.045 | - | 0.12 | 0.05/0.06 |  |
| 120-139 | 0 | 0.088 | - | 0.088 | 0.01 | 0.16 | 0.05/0.07 |  |
| 100-119 | 0 | 0.192 | - | 0.192 | 0.11 | 0.27 | 0.08/0.12 |  |
