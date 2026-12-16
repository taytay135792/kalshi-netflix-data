# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 23:27 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0394 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0088 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2721 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1129 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5702 |

Open weeks marked to fair: $-14.06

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
| <60 | 14 | 0.490 | 0.65 | 0.570 | 0.50 | - | 0.64/0.65 |  |
| 160+ | 14 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 14 | 0.136 | 0.09 | 0.113 | 0.04 | 0.19 | 0.09/0.1 |  |
| 60-79 | 14 | 0.324 | 0.22 | 0.272 | 0.20 | - | 0.2/0.23 |  |
| 140-159 | 14 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 14 | 0.009 | - | 0.009 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 14 | 0.039 | 0.04 | 0.039 | - | 0.11 | 0.03/0.04 |  |
