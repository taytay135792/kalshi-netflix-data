# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-17 15:29 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2724 |
| KXTRUTHSOCIAL-26DEC19-B89 | -25 | 0.0865 |
| KXTRUTHSOCIAL-26DEC19-T60 | +25 | 0.6253 |

Open weeks marked to fair: $11.16

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 25 posts: median 1.9 min, 90th pct 2.7 min, max 3.2 min
- Feed delay (10-minute poller): 25 posts: median 4.0 min, 90th pct 9.6 min, max 10.7 min
- Posts known to the model: 12009 (latest 2026-12-17 10:03:43.100000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 29 | 0.761 | 0.49 | 0.625 | - | - | 0.48/0.52 | 1 new post(s) in the last 30 min |
| 160+ | 29 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 29 | 0.023 | 0.15 | 0.086 | - | - | 0.15/0.16 | 1 new post(s) in the last 30 min |
| 60-79 | 29 | 0.215 | 0.33 | 0.272 | - | - | 0.29/0.34 | 1 new post(s) in the last 30 min |
| 140-159 | 29 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 120-139 | 29 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 29 | 0.002 | 0.04 | 0.021 | - | - | 0.03/0.05 | 1 new post(s) in the last 30 min |
