# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 16:49 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0474 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0112 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3519 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1737 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.4294 |

Open weeks marked to fair: $-12.19

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 25 posts: median 1.9 min, 90th pct 2.7 min, max 3.2 min
- Feed delay (10-minute poller): 25 posts: median 4.0 min, 90th pct 9.6 min, max 10.7 min
- Posts known to the model: 12009 (latest 2026-12-17 10:03:43.100000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 29 | 0.339 | 0.52 | 0.429 | 0.35 | - | 0.49/0.51 |  |
| 160+ | 29 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 29 | 0.188 | 0.16 | 0.174 | 0.10 | 0.25 | 0.15/0.16 |  |
| 60-79 | 29 | 0.404 | 0.3 | 0.352 | 0.28 | 0.43 | 0.31/0.33 |  |
| 140-159 | 29 | 0.002 | 0.01 | 0.006 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 29 | 0.012 | 0.01 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 29 | 0.055 | 0.04 | 0.047 | - | 0.12 | 0.04/0.05 |  |
