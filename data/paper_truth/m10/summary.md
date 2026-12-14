# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-14 04:41 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.1828 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.1271 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.1949 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.1236 |

Open weeks marked to fair: $4.05

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-10: feed 11, Kalshi 11; 2026-12-11: feed 2, Kalshi 2; 2026-12-12: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 1 posts: median 1.5 min, 90th pct 1.5 min, max 1.5 min
- Feed delay (10-minute poller): 1 posts: median 7.3 min, 90th pct 7.3 min, max 7.3 min
- Posts known to the model: 11985 (latest 2026-12-13 17:14:07.502000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 5 | 0.037 | 0.21 | 0.124 | 0.05 | - | 0.16/0.19 |  |
| 160+ | 5 | 0.067 | 0.08 | 0.073 | - | 0.15 | 0.07/0.08 |  |
| 80-99 | 5 | 0.241 | 0.21 | 0.226 | 0.15 | 0.30 | 0.21/0.22 |  |
| 60-79 | 5 | 0.140 | 0.25 | 0.195 | 0.12 | - | 0.25/0.31 |  |
| 140-159 | 5 | 0.095 | 0.08 | 0.087 | 0.01 | 0.16 | 0.08/0.09 |  |
| 120-139 | 5 | 0.174 | 0.08 | 0.127 | 0.05 | 0.20 | 0.08/0.09 |  |
| 100-119 | 5 | 0.246 | 0.12 | 0.183 | 0.11 | 0.26 | 0.12/0.13 |  |
