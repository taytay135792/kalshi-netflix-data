# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-30 21:07 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0914 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.4626 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2708 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1403 |

Open weeks marked to fair: $0.97

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 173 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 173 posts: median 5.9 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12155 (latest 2026-12-30 08:49:53.454000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 39 | 0.131 | 0.15 | 0.140 | - | 0.22 | 0.15/0.16 |  |
| 160+ | 39 | 0.000 | 0.03 | 0.015 | - | - | 0.02/0.04 | fair outside 3-97% |
| 80-99 | 39 | 0.282 | 0.26 | 0.271 | 0.20 | 0.35 | 0.27/0.29 |  |
| 60-79 | 39 | 0.515 | 0.41 | 0.463 | - | 0.54 | 0.4/0.42 |  |
| 140-159 | 39 | 0.001 | - | 0.001 | - | - | 0.02/0.04 | fair outside 3-97% |
| 120-139 | 39 | 0.009 | 0.06 | 0.034 | - | 0.11 | 0.04/0.06 |  |
| 100-119 | 39 | 0.063 | 0.12 | 0.091 | 0.02 | 0.17 | 0.12/0.14 |  |
