# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 18:29 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 179 contracts, P&L $-21.08 (-11.8c per contract), round trips 79%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3969 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.4843 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0061 |

Open weeks marked to fair: $-4.52

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 128 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 129 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12111 (latest 2026-12-25 13:29:24.397000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 81 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 81 | 0.002 | 0.01 | 0.006 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 80-99 | 81 | 0.459 | 0.51 | 0.484 | - | - | 0.5/0.52 | 1 new post(s) in the last 30 min |
| 60-79 | 81 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 140-159 | 81 | 0.015 | 0.04 | 0.028 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 81 | 0.100 | 0.1 | 0.100 | - | - | 0.09/0.1 | 1 new post(s) in the last 30 min |
| 100-119 | 81 | 0.424 | 0.37 | 0.397 | - | - | 0.37/0.39 | 1 new post(s) in the last 30 min |
