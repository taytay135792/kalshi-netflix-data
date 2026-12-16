# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 18:36 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0451 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0114 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2627 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1274 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5468 |

Open weeks marked to fair: $-13.06

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 7 posts: median 2.1 min, 90th pct 2.7 min, max 2.9 min
- Feed delay (10-minute poller): 7 posts: median 2.3 min, 90th pct 9.5 min, max 10.5 min
- Posts known to the model: 11991 (latest 2026-12-16 13:05:56.874000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 11 | 0.454 | 0.64 | 0.547 | 0.47 | - | 0.63/0.64 |  |
| 160+ | 11 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 11 | 0.155 | 0.1 | 0.127 | 0.05 | 0.20 | 0.09/0.1 |  |
| 60-79 | 11 | 0.326 | 0.2 | 0.263 | 0.19 | - | 0.19/0.2 |  |
| 140-159 | 11 | 0.003 | 0.02 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 11 | 0.013 | 0.01 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 11 | 0.050 | 0.04 | 0.045 | - | 0.12 | 0.03/0.04 |  |
