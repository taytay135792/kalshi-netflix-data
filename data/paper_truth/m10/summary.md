# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 22:57 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0409 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0096 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2754 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1165 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5612 |

Open weeks marked to fair: $-13.86

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 10 posts: median 1.7 min, 90th pct 2.6 min, max 2.9 min
- Feed delay (10-minute poller): 10 posts: median 3.6 min, 90th pct 8.9 min, max 10.5 min
- Posts known to the model: 11994 (latest 2026-12-16 17:02:13.810000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 14 | 0.472 | 0.65 | 0.561 | 0.49 | - | 0.63/0.65 |  |
| 160+ | 14 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 14 | 0.143 | 0.09 | 0.117 | 0.04 | 0.19 | 0.09/0.1 |  |
| 60-79 | 14 | 0.331 | 0.22 | 0.275 | 0.20 | - | 0.19/0.22 |  |
| 140-159 | 14 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 14 | 0.010 | - | 0.010 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 14 | 0.042 | 0.04 | 0.041 | - | 0.12 | 0.03/0.04 |  |
