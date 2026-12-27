# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-27 10:18 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 134 contracts, P&L $-19.25 (-14.4c per contract), round trips 70%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 32 | 134 | 0.699 | $-19.25 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | ? |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | ? |

Open weeks marked to fair: $7.43

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 134 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 134 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12116 (latest 2026-12-26 21:12:12.779000-05:00)

## Quotes this refresh

No open weekly markets.
