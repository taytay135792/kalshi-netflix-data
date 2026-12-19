# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-19 20:43 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.005 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.005 |
| KXTRUTHSOCIAL-26DEC19-B69 | +7 | 0.0836 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0057 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.9057 |

Open weeks marked to fair: $-22.83

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 40 posts: median 1.8 min, 90th pct 2.7 min, max 11.5 min
- Feed delay (10-minute poller): 40 posts: median 3.7 min, 90th pct 10.4 min, max 17.3 min
- Posts known to the model: 12024 (latest 2026-12-19 15:23:25.007000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 44 | 0.941 | 0.87 | 0.906 | - | - | 0.83/0.88 | 1 new post(s) in the last 30 min |
| 160+ | 44 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 80-99 | 44 | 0.002 | 0.01 | 0.006 | - | - | 0.01/0.03 | 1 new post(s) in the last 30 min |
| 60-79 | 44 | 0.057 | 0.11 | 0.084 | - | - | 0.1/0.12 | 1 new post(s) in the last 30 min |
| 140-159 | 44 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 44 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 100-119 | 44 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.03 | 1 new post(s) in the last 30 min |
