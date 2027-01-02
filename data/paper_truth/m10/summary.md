# Truth Social weekly paper market-making - 10-minute version

_Updated 2027-01-02 11:53 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0181 |
| KXTRUTHSOCIAL-27JAN02-B69 | -10 | 0.6134 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.1219 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.2188 |

Open weeks marked to fair: $-6.28

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8; 2027-01-01: feed 5, Kalshi 5)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 190 posts: median 1.9 min, 90th pct 3.4 min, max 18.6 min
- Feed delay (10-minute poller): 190 posts: median 6.3 min, 90th pct 10.7 min, max 22.1 min
- Posts known to the model: 12172 (latest 2027-01-02 03:23:27.778000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 56 | 0.288 | 0.15 | 0.219 | 0.14 | - | 0.11/0.23 |  |
| 160+ | 56 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 80-99 | 56 | 0.104 | 0.14 | 0.122 | - | 0.20 | 0.09/0.14 |  |
| 60-79 | 56 | 0.587 | 0.64 | 0.613 | 0.54 | - | 0.64/0.73 |  |
| 140-159 | 56 | 0.001 | - | 0.001 | - | - | /0.01 | fair outside 3-97% |
| 120-139 | 56 | 0.003 | - | 0.003 | - | - | /0.02 | fair outside 3-97% |
| 100-119 | 56 | 0.018 | - | 0.018 | - | - | /0.05 | fair outside 3-97% |
