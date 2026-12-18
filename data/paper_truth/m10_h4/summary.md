# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-18 12:21 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2135 |
| KXTRUTHSOCIAL-26DEC19-B89 | -25 | 0.0406 |
| KXTRUTHSOCIAL-26DEC19-T60 | +25 | 0.6699 |

Open weeks marked to fair: $14.89

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11)
- Posts in the last 30 min: 5
- Feed delay (2-minute poller): 31 posts: median 1.7 min, 90th pct 2.6 min, max 3.2 min
- Feed delay (10-minute poller): 31 posts: median 3.7 min, 90th pct 8.8 min, max 10.7 min
- Posts known to the model: 12015 (latest 2026-12-18 07:10:20.766000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.790 | 0.55 | 0.670 | - | - | 0.52/0.58 | 5 new post(s) in the last 30 min |
| 160+ | 35 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | 5 new post(s) in the last 30 min |
| 80-99 | 35 | 0.021 | 0.06 | 0.041 | - | - | 0.05/0.06 | 5 new post(s) in the last 30 min |
| 60-79 | 35 | 0.187 | 0.24 | 0.213 | - | - | 0.23/0.24 | 5 new post(s) in the last 30 min |
| 140-159 | 35 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | 5 new post(s) in the last 30 min |
| 120-139 | 35 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | 5 new post(s) in the last 30 min |
| 100-119 | 35 | 0.002 | 0.04 | 0.021 | - | - | 0.03/0.04 | 5 new post(s) in the last 30 min |
