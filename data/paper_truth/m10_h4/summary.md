# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2027-01-02 01:32 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 180 contracts, P&L $17.50 (9.7c per contract), round trips 50%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 15 | 65 | 0.769 | $-12.00 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.036 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.6869 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1209 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1961 |

Open weeks marked to fair: $7.53

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 188 posts: median 1.9 min, 90th pct 3.2 min, max 18.6 min
- Feed delay (10-minute poller): 188 posts: median 6.2 min, 90th pct 10.7 min, max 22.1 min
- Posts known to the model: 12171 (latest 2027-01-01 20:23:54.317000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 55 | 0.222 | 0.17 | 0.196 | - | - | 0.13/0.19 | 1 new post(s) in the last 30 min |
| 160+ | 55 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 55 | 0.052 | 0.19 | 0.121 | - | - | 0.1/0.19 | 1 new post(s) in the last 30 min |
| 60-79 | 55 | 0.724 | 0.65 | 0.687 | - | - | 0.63/0.68 | 1 new post(s) in the last 30 min |
| 140-159 | 55 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 120-139 | 55 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 55 | 0.002 | 0.07 | 0.036 | - | - | 0.04/0.07 | 1 new post(s) in the last 30 min |
