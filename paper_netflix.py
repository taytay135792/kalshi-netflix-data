"""
Paper market-making on Kalshi's #2 Netflix show / movie markets.

Strategy (from the Dec 2025 - Dec 2026 backtest):
  * Only events that opened less than WINDOW_H hours ago.
  * Only titles Kalshi listed when the event opened (created within 1h of the
    event's first market). Titles added later are new releases - left alone.
  * Offer to SELL Yes at  ceil((mid * SHRINK + MARGIN) * 100) / 100,
    but never at or below the best bid (stay a maker). Never bid.
  * A real Kalshi trade where the taker bought Yes ABOVE our offer counts as a
    paper fill: min(trade size, CLIP) contracts, up to POS_CAP per title.
  * After settlement each fill scores: + price if the title was NOT #2,
    - (1 - price) if it was, minus Kalshi's maker fee (assumed charged).

Read-only: uses Kalshi's public market data. Never signs in, never trades.

Files written to data/:
  quotes.csv        every paper offer posted (one row per title per run)
  fills.csv         every paper fill
  pnl_by_event.csv  settled results per weekly event
  book.csv          order-book picture behind every offer: best bid/ask, size
                    already offered at or below our price, whether we'd be best
  incentives.csv    any Kalshi liquidity/volume reward programs on these series
  summary.md        human-readable running scorecard
  state.json        last-run bookkeeping (trade cursor per market)
"""
import csv
import json
import math
import pathlib
import time
from datetime import datetime, timedelta, timezone

import requests

API = "https://api.elections.kalshi.com/trade-api/v2"
SERIES = ["KXNETFLIXRANKSHOWRUNNERUP", "KXNETFLIXRANKMOVIERUNNERUP"]
SHRINK, MARGIN, WINDOW_H = 0.65, 0.10, 24   # was 48; Dec 12 re-test: offers made money in hours 0-24 in both halves, lost in 24-48h in the test half
CLIP, POS_CAP, MAKER_RATE = 5, 25, 0.0175
QUOTE_MAX_AGE_MIN = 30          # offers are reposted every 10 min; older than this means the bot was down

DATA = pathlib.Path("data")
DATA.mkdir(exist_ok=True)
NOW = datetime.now(timezone.utc)

QUOTE_COLS = ["ts", "series", "event", "ticker", "title", "bid", "ask", "mid", "fair", "offer", "hours_since_open"]
FILL_COLS = ["trade_ts", "series", "event", "ticker", "title", "offer", "trade_price", "qty", "fee"]
BOOK_COLS = ["ts", "ticker", "offer", "best_bid", "best_ask", "best_ask_size",
             "size_ahead_at_or_below_offer", "offer_would_be_best", "ask_size_within_5c_of_offer"]
INC_COLS = ["seen_ts", "id", "series_ticker", "event_ticker", "market_ticker", "incentive_type",
            "start_date", "end_date", "reward_dollars", "target_size", "discount_factor_bps"]
PNL_COLS = ["event", "series", "settled_ts", "winner", "fills", "contracts", "pnl", "pnl_per_contract"]


# ----------------------------------------------------------------- helpers
def get(path, params=None):
    for attempt in range(8):
        try:
            r = requests.get(API + path, params=params, timeout=30)
        except requests.RequestException:
            time.sleep(2 + attempt)
            continue
        if r.status_code == 429:
            time.sleep(2 * (attempt + 1))
            continue
        r.raise_for_status()
        return r.json()
    raise RuntimeError(f"Kalshi API kept failing on {path}")


def paginate(path, key, params):
    cursor = None
    while True:
        p = dict(params, limit=1000)
        if cursor:
            p["cursor"] = cursor
        d = get(path, p)
        yield from d.get(key, [])
        cursor = d.get("cursor")
        if not cursor or not d.get(key):
            return


def price(m, field):
    """Kalshi has returned prices as cents ints and as '0.42' dollar strings."""
    v = m.get(f"{field}_dollars")
    if v not in (None, ""):
        return float(v)
    v = m.get(field)
    if v in (None, ""):
        return None
    v = float(v)
    return v / 100 if v > 1 else v


def ts(s):
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def fee(p, c):
    return math.ceil(MAKER_RATE * c * p * (1 - p) * 100) / 100


def read_csv(name, cols):
    f = DATA / name
    if not f.exists():
        return []
    with f.open() as fh:
        return list(csv.DictReader(fh))


def write_csv(name, cols, rows):
    with (DATA / name).open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def append_csv(name, cols, rows):
    f = DATA / name
    new = not f.exists()
    with f.open("a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        if new:
            w.writeheader()
        w.writerows(rows)


# ----------------------------------------------------------------- steps
def events_by_series(status):
    out = {}
    for s in SERIES:
        for m in paginate("/markets", "markets", {"series_ticker": s, "status": status}):
            out.setdefault(m["event_ticker"], []).append(dict(m, series=s))
    return out


def post_quotes(open_events):
    """Paper offers for open-listed titles in events younger than WINDOW_H."""
    quotes = []
    for ev, ms in open_events.items():
        first = min(ts(m["created_time"]) for m in ms)
        age_h = (NOW - first).total_seconds() / 3600
        if age_h > WINDOW_H:
            continue
        for m in ms:
            if ts(m["created_time"]) - first > timedelta(hours=1):
                continue                                   # added after open: a new release, skip
            bid, ask = price(m, "yes_bid"), price(m, "yes_ask")
            if bid is None or ask is None or ask <= 0:
                continue
            mid = (bid + ask) / 2
            fair = min(max(mid * SHRINK, 0.01), 0.99)
            offer = min(math.ceil((fair + MARGIN) * 100) / 100, 0.99)
            # stay a maker: never offer at or below the best bid (that would trade instantly)
            offer = min(max(offer, round(bid + 0.01, 2)), 0.99)
            quotes.append(dict(ts=NOW.isoformat(), series=m["series"], event=ev, ticker=m["ticker"],
                               title=m.get("yes_sub_title") or m.get("subtitle") or "",
                               bid=bid, ask=ask, mid=round(mid, 4), fair=round(fair, 4),
                               offer=offer, hours_since_open=round(age_h, 1)))
    append_csv("quotes.csv", QUOTE_COLS, quotes)
    return quotes


def log_book(quotes):
    """Snapshot the order book behind each offer. Kalshi returns bids only: a Yes
    ask at price p is a No bid at 1 - p."""
    rows = []
    for q in quotes:
        try:
            ob = get(f"/markets/{q['ticker']}/orderbook").get("orderbook_fp", {})
        except Exception as e:
            print("orderbook", q["ticker"], e)
            continue
        yes = [(float(p), float(c)) for p, c in ob.get("yes_dollars") or []]
        asks = sorted((round(1 - float(p), 2), float(c)) for p, c in ob.get("no_dollars") or [])
        offer = float(q["offer"])
        best_bid = max((p for p, _ in yes), default=None)
        best_ask, best_ask_size = (asks[0] if asks else (None, 0.0))
        rows.append(dict(ts=q["ts"], ticker=q["ticker"], offer=offer, best_bid=best_bid,
                         best_ask=best_ask, best_ask_size=best_ask_size,
                         size_ahead_at_or_below_offer=sum(c for p, c in asks if p <= offer + 1e-9),
                         offer_would_be_best=best_ask is None or offer < best_ask - 1e-9,
                         ask_size_within_5c_of_offer=sum(c for p, c in asks if p <= offer + 0.05 + 1e-9)))
    append_csv("book.csv", BOOK_COLS, rows)
    return rows


def log_incentives():
    seen = {r["id"] for r in read_csv("incentives.csv", INC_COLS)}
    new, active = [], []
    for s in SERIES + ["KXNETFLIXRANKSHOW", "KXNETFLIXRANKMOVIE"]:
        try:
            progs = get("/incentive_programs", {"series_ticker": s, "status": "all", "limit": 10000}) \
                .get("incentive_programs", [])
        except Exception as e:
            print("incentives", s, e)
            continue
        for p in progs:
            row = dict(seen_ts=NOW.isoformat(), id=p["id"], series_ticker=p.get("series_ticker"),
                       event_ticker=p.get("event_ticker"), market_ticker=p.get("market_ticker"),
                       incentive_type=p.get("incentive_type"), start_date=p.get("start_date"),
                       end_date=p.get("end_date"), reward_dollars=(p.get("period_reward") or 0) / 10000,
                       target_size=p.get("target_size_fp"), discount_factor_bps=p.get("discount_factor_bps"))
            if p["id"] not in seen:
                new.append(row)
            if ts(p["start_date"]) <= NOW <= ts(p["end_date"]):
                active.append(row)
    append_csv("incentives.csv", INC_COLS, new)
    return active


def check_fills(state):
    """Match real trades since last check against the offer that was live at the time."""
    quotes = read_csv("quotes.csv", QUOTE_COLS)
    fills = read_csv("fills.csv", FILL_COLS)
    pos = {}
    for f in fills:
        pos[f["ticker"]] = pos.get(f["ticker"], 0) + float(f["qty"])
    by_ticker = {}
    for q in quotes:
        by_ticker.setdefault(q["ticker"], []).append(q)
    cutoff = NOW - timedelta(hours=WINDOW_H + 2)
    new = []
    for tk, qs in by_ticker.items():
        qs.sort(key=lambda q: q["ts"])
        if ts(qs[-1]["ts"]) < cutoff and tk not in state.get("pending", []):
            continue                                       # finished long ago
        since = state["last_trade_ts"].get(tk, qs[0]["ts"])
        trades = list(paginate("/markets/trades", "trades",
                               {"ticker": tk, "min_ts": int(ts(since).timestamp())}))
        trades.sort(key=lambda t: t["created_time"])
        latest = since
        for t in trades:
            tt = t["created_time"]
            if tt <= since:
                continue
            latest = max(latest, tt)
            live = [q for q in qs if q["ts"] <= tt]
            if not live:
                continue
            q = live[-1]
            age_min = (ts(tt) - ts(q["ts"])).total_seconds() / 60
            if age_min > QUOTE_MAX_AGE_MIN:
                continue
            tp = price(t, "yes_price")
            if t.get("taker_side") != "yes" or tp is None or tp <= float(q["offer"]):
                continue
            have = pos.get(tk, 0)
            c = min(float(t.get("count_fp") or t.get("count") or 0), CLIP, POS_CAP - have)
            if c <= 0:
                continue
            pos[tk] = have + c
            px = float(q["offer"])
            new.append(dict(trade_ts=tt, series=q["series"], event=q["event"], ticker=tk,
                            title=q["title"], offer=px, trade_price=tp, qty=c, fee=fee(px, c)))
        state["last_trade_ts"][tk] = latest
    append_csv("fills.csv", FILL_COLS, new)
    return new


def score_settled(settled_events):
    fills = read_csv("fills.csv", FILL_COLS)
    done = {r["event"] for r in read_csv("pnl_by_event.csv", PNL_COLS)}
    rows = []
    for ev in sorted({f["event"] for f in fills} - done):
        ms = settled_events.get(ev)
        if not ms:
            continue
        result = {m["ticker"]: m.get("result") for m in ms}
        winner = next((m.get("yes_sub_title") for m in ms if m.get("result") == "yes"), "")
        pnl = contracts = n = 0.0
        for f in fills:
            if f["event"] != ev:
                continue
            px, q = float(f["offer"]), float(f["qty"])
            won = result.get(f["ticker"]) == "yes"
            pnl += q * ((-(1 - px)) if won else px) - float(f["fee"])
            contracts += q
            n += 1
        rows.append(dict(event=ev, series=ms[0]["series"], settled_ts=NOW.isoformat(), winner=winner,
                         fills=int(n), contracts=contracts, pnl=round(pnl, 2),
                         pnl_per_contract=round(pnl / contracts, 4) if contracts else 0))
    append_csv("pnl_by_event.csv", PNL_COLS, rows)


def write_summary(quotes, book=(), active_inc=()):
    pnl = read_csv("pnl_by_event.csv", PNL_COLS)
    fills = read_csv("fills.csv", FILL_COLS)
    settled = {r["event"] for r in pnl}
    open_fills = [f for f in fills if f["event"] not in settled]
    tot = sum(float(r["pnl"]) for r in pnl)
    ctr = sum(float(r["contracts"]) for r in pnl)
    lines = [
        "# Netflix #2 paper market-making - scorecard",
        "",
        f"_Updated {NOW:%Y-%m-%d %H:%M} UTC. Paper only: nothing is traded._",
        "",
        f"Rules: offer Yes at market mid x {SHRINK} + {MARGIN*100:.0f}c on titles listed at open, "
        f"first {WINDOW_H}h of each week only; up to {CLIP} contracts per trade, {POS_CAP} per title.",
        "",
        "## Settled weeks",
        "",
        f"**{len(pnl)} events, {ctr:.0f} contracts, P&L ${tot:.2f}"
        + (f" ({tot/ctr*100:.1f}c per contract)**" if ctr else "**"),
        f"Profitable events: {sum(float(r['pnl']) > 0 for r in pnl)} of {len(pnl)}",
        "",
        "Backtest expectation: Dec 12 re-test of offers in the first 24h made ~+15c/contract in the test half, ~73% of weeks profitable (small and concentrated; first 48h was ~-2c in the test half).",
        "",
        "| event | winner | fills | contracts | P&L |",
        "|---|---|---|---|---|",
    ]
    for r in pnl[-20:][::-1]:
        lines.append(f"| {r['event']} | {r['winner']} | {r['fills']} | {float(r['contracts']):.0f} | ${float(r['pnl']):.2f} |")
    lines += ["", "## Open positions (waiting for Netflix's Tuesday chart)", ""]
    if open_fills:
        agg = {}
        for f in open_fills:
            a = agg.setdefault((f["event"], f["title"]), [0.0, 0.0])
            a[0] += float(f["qty"]); a[1] += float(f["qty"]) * float(f["offer"])
        lines += ["| event | title | contracts sold | avg price |", "|---|---|---|---|"]
        for (ev, title), (q, notional) in sorted(agg.items()):
            lines.append(f"| {ev} | {title} | {q:.0f} | {notional/q:.2f} |")
    else:
        lines.append("None.")
    lines += ["", "## Kalshi reward programs active now on Netflix markets", ""]
    if active_inc:
        lines += ["| market | type | ends | reward | target size |", "|---|---|---|---|---|"]
        for a in active_inc:
            lines.append(f"| {a['market_ticker']} | {a['incentive_type']} | {a['end_date']} | ${a['reward_dollars']:.0f} | {a['target_size']} |")
    else:
        lines.append("None.")
    lines += ["", "## Offers posted this run", ""]
    if quotes:
        bk = {b["ticker"]: b for b in book}
        lines += ["| title | market bid/ask | fair | our offer | would be best ask? | contracts offered at or below ours | hours since open |",
                  "|---|---|---|---|---|---|---|"]
        for q in sorted(quotes, key=lambda q: -q["mid"]):
            b = bk.get(q["ticker"], {})
            best = "yes" if b.get("offer_would_be_best") else ("no" if b else "?")
            ahead = f"{b['size_ahead_at_or_below_offer']:.0f}" if b else "?"
            lines.append(f"| {q['title']} | {q['bid']:.2f} / {q['ask']:.2f} | {q['fair']:.2f} | {q['offer']:.2f} | {best} | {ahead} | {q['hours_since_open']} |")
    else:
        lines.append(f"None - outside the first-{WINDOW_H}h window.")
    (DATA / "summary.md").write_text("\n".join(lines) + "\n")


def main():
    state_file = DATA / "state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    state.setdefault("last_trade_ts", {})
    open_events = events_by_series("open")
    quotes = post_quotes(open_events)
    book = log_book(quotes)
    active_inc = log_incentives()
    new_fills = check_fills(state)
    settled = events_by_series("settled")
    score_settled(settled)
    write_summary(quotes, book, active_inc)
    state["last_run"] = NOW.isoformat()
    state_file.write_text(json.dumps(state, indent=1, sort_keys=True))
    try:   # shadow model: prices each new week once at open, scores itself after settlement (never trades)
        import netflix_model
        all_open, all_settled = dict(open_events), dict(settled)
        for s in ["KXNETFLIXRANKSHOW", "KXNETFLIXRANKMOVIE"]:
            for st, dst in (("open", all_open), ("settled", all_settled)):
                for m in paginate("/markets", "markets", {"series_ticker": s, "status": st}):
                    dst.setdefault(m["event_ticker"], []).append(dict(m, series=s))
        n_model = netflix_model.run(all_open, price)
        netflix_model.scorecard(all_settled)
        if n_model: print(f"model priced {n_model} titles")
        import paper_model                                   # paper strategy B: model-checked offers, first 48h
        nq, nf = paper_model.run(all_open, all_settled, price, paginate)
        print(f"strategy B: {nq} offers, {nf} new fills")
    except Exception as e:
        print("model / strategy B failed:", e)
    try:
        import fetch_pageviews; fetch_pageviews.maybe_launch()   # daily Wikipedia page views (research input)
    except Exception as e:
        print("pageviews launch failed:", e)
    try:
        import fetch_media; fetch_media.maybe_launch()           # TMDB + YouTube (only if API keys are set)
    except Exception as e:
        print("media launch failed:", e)
    try:
        import fetch_truth; fetch_truth.main()                   # Truth Social post times (research for count markets)
    except Exception as e:
        print("truth fetch failed:", e)
    print(f"{len(quotes)} offers posted, {len(new_fills)} new fills, "
          f"{len(open_events)} open events")


if __name__ == "__main__":
    main()
