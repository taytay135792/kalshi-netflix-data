# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-28 00:41 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 219 contracts, P&L $-40.42 (-18.5c per contract), round trips 64%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 8 | 40 | 0.0 | $-19.34 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1512 |
| KXTRUTHSOCIAL-27JAN02-B89 | +11 | 0.2428 |
| KXTRUTHSOCIAL-27JAN02-T60 | -23 | 0.2191 |

Open weeks marked to fair: $3.03

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 140 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 140 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12122 (latest 2026-12-27 16:26:13.868000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 6 | 0.108 | 0.33 | 0.219 | 0.14 | 0.35 | 0.34/0.35 |  |
| 160+ | 6 | 0.009 | 0.05 | 0.029 | - | - | 0.05/0.06 | fair outside 3-97% |
| 80-99 | 6 | 0.306 | 0.18 | 0.243 | 0.17 | 0.32 | 0.18/0.19 |  |
| 60-79 | 6 | 0.276 | 0.28 | 0.278 | 0.20 | 0.35 | 0.28/0.3 |  |
| 140-159 | 6 | 0.027 | 0.04 | 0.033 | - | 0.11 | 0.04/0.05 |  |
| 120-139 | 6 | 0.083 | 0.05 | 0.066 | - | 0.14 | 0.05/0.06 |  |
| 100-119 | 6 | 0.192 | 0.11 | 0.151 | 0.08 | 0.23 | 0.1/0.11 |  |
