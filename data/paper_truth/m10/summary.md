# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 13:08 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0542 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0196 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3248 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1734 |
| KXTRUTHSOCIAL-26DEC19-T60 | -11 | 0.38 |

Open weeks marked to fair: $-11.40

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 23 posts: median 1.9 min, 90th pct 2.8 min, max 3.2 min
- Feed delay (10-minute poller): 23 posts: median 3.8 min, 90th pct 8.7 min, max 10.7 min
- Posts known to the model: 12007 (latest 2026-12-17 07:27:25.831000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 27 | 0.330 | 0.43 | 0.380 | 0.30 | 0.50 | 0.49/0.53 |  |
| 160+ | 27 | 0.001 | 0.01 | 0.006 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 27 | 0.197 | 0.15 | 0.173 | 0.10 | 0.25 | 0.15/0.19 |  |
| 60-79 | 27 | 0.380 | 0.27 | 0.325 | 0.25 | 0.40 | 0.27/0.29 |  |
| 140-159 | 27 | 0.005 | 0.01 | 0.007 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 27 | 0.019 | 0.02 | 0.020 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 27 | 0.068 | 0.04 | 0.054 | - | 0.13 | 0.04/0.05 |  |
