# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-15 01:33 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.1462 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0877 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2631 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.2295 |

Open weeks marked to fair: $-1.70

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-11: feed 2, Kalshi 2; 2026-12-12: feed 13, Kalshi 13; 2026-12-13: feed 5, Kalshi 5)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 2 posts: median 2.0 min, 90th pct 2.5 min, max 2.6 min
- Feed delay (10-minute poller): 2 posts: median 8.9 min, 90th pct 10.2 min, max 10.5 min
- Posts known to the model: 11986 (latest 2026-12-14 06:11:33.346000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 6 | 0.119 | 0.34 | 0.230 | 0.15 | - | 0.34/0.36 |  |
| 160+ | 6 | 0.018 | 0.06 | 0.039 | - | 0.11 | 0.06/0.07 |  |
| 80-99 | 6 | 0.282 | 0.18 | 0.231 | 0.16 | 0.31 | 0.18/0.19 |  |
| 60-79 | 6 | 0.256 | 0.27 | 0.263 | 0.19 | - | 0.25/0.27 |  |
| 140-159 | 6 | 0.038 | 0.05 | 0.044 | - | 0.12 | 0.05/0.06 |  |
| 120-139 | 6 | 0.096 | 0.08 | 0.088 | 0.01 | 0.16 | 0.06/0.07 |  |
| 100-119 | 6 | 0.192 | 0.1 | 0.146 | 0.07 | 0.22 | 0.09/0.1 |  |
