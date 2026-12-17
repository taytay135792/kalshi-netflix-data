# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 07:58 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0423 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0129 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.2574 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1119 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5696 |

Open weeks marked to fair: $-13.35

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 15 posts: median 1.8 min, 90th pct 2.9 min, max 3.2 min
- Feed delay (10-minute poller): 15 posts: median 3.5 min, 90th pct 9.8 min, max 10.7 min
- Posts known to the model: 11999 (latest 2026-12-16 18:49:13.326000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 19 | 0.499 | 0.64 | 0.570 | 0.49 | - | 0.66/0.68 |  |
| 160+ | 19 | 0.001 | 0.02 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 19 | 0.134 | 0.09 | 0.112 | 0.04 | 0.19 | 0.08/0.09 |  |
| 60-79 | 19 | 0.305 | 0.21 | 0.257 | 0.18 | 0.33 | 0.19/0.2 |  |
| 140-159 | 19 | 0.004 | - | 0.004 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 19 | 0.013 | - | 0.013 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 19 | 0.045 | 0.04 | 0.042 | - | 0.12 | 0.03/0.04 |  |
