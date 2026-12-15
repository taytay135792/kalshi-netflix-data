# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-15 21:34 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0811 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0325 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2702 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1781 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.4216 |

Open weeks marked to fair: $-8.96

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-12: feed 13, Kalshi 13; 2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 2 posts: median 2.0 min, 90th pct 2.5 min, max 2.6 min
- Feed delay (10-minute poller): 2 posts: median 8.9 min, 90th pct 10.2 min, max 10.5 min
- Posts known to the model: 11986 (latest 2026-12-14 06:11:33.346000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 6 | 0.293 | 0.55 | 0.422 | 0.35 | - | 0.54/0.57 |  |
| 160+ | 6 | 0.003 | 0.02 | 0.011 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 6 | 0.226 | 0.13 | 0.178 | 0.10 | 0.25 | 0.12/0.13 |  |
| 60-79 | 6 | 0.330 | 0.21 | 0.270 | 0.20 | - | 0.21/0.23 |  |
| 140-159 | 6 | 0.010 | 0.03 | 0.020 | - | - | 0.03/0.04 | fair outside 3-97% |
| 120-139 | 6 | 0.035 | 0.03 | 0.033 | - | 0.11 | 0.03/0.04 |  |
| 100-119 | 6 | 0.102 | 0.06 | 0.081 | 0.01 | 0.16 | 0.06/0.07 |  |
