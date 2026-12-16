# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 14:25 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0424 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0161 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2349 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1221 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5826 |

Open weeks marked to fair: $-13.25

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 2 posts: median 2.0 min, 90th pct 2.5 min, max 2.6 min
- Feed delay (10-minute poller): 2 posts: median 8.9 min, 90th pct 10.2 min, max 10.5 min
- Posts known to the model: 11986 (latest 2026-12-14 06:11:33.346000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 6 | 0.515 | 0.65 | 0.583 | 0.51 | - | 0.64/0.65 |  |
| 160+ | 6 | 0.001 | 0.02 | 0.010 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 6 | 0.134 | 0.11 | 0.122 | 0.05 | 0.20 | 0.1/0.11 |  |
| 60-79 | 6 | 0.290 | 0.18 | 0.235 | 0.16 | - | 0.18/0.19 |  |
| 140-159 | 6 | 0.003 | 0.02 | 0.011 | - | - | 0.02/0.03 | fair outside 3-97% |
| 120-139 | 6 | 0.012 | 0.02 | 0.016 | - | - | 0.02/0.03 | fair outside 3-97% |
| 100-119 | 6 | 0.045 | 0.04 | 0.042 | - | 0.12 | 0.04/0.05 |  |
