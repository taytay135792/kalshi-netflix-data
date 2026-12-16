# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 17:36 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0348 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0099 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2357 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1037 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.6147 |

Open weeks marked to fair: $-14.35

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 3 posts: median 2.6 min, 90th pct 2.8 min, max 2.9 min
- Feed delay (10-minute poller): 3 posts: median 8.8 min, 90th pct 10.1 min, max 10.5 min
- Posts known to the model: 11987 (latest 2026-12-16 10:17:03.236000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 7 | 0.529 | 0.7 | 0.615 | 0.54 | - | 0.7/0.71 |  |
| 160+ | 7 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 7 | 0.127 | 0.08 | 0.104 | 0.03 | 0.18 | 0.08/0.09 |  |
| 60-79 | 7 | 0.291 | 0.18 | 0.236 | 0.16 | - | 0.17/0.18 |  |
| 140-159 | 7 | 0.002 | 0.02 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 7 | 0.010 | 0.01 | 0.010 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 7 | 0.040 | 0.03 | 0.035 | - | 0.11 | 0.03/0.04 |  |
