"""Paper market-making on Kalshi's weekly Truth Social post-count markets (KXTRUTHSOCIAL).

Three versions run side by side:
  m10    - refreshes every 10 minutes (the GitHub job's normal cycle; matches the backtest)
  m2     - refreshes every 2 minutes (a background loop on the same runner)
  m10_h4 - like m10, but the model's daily average adapts faster (half-life 4 days instead of 14).
           Added Dec 13 after the frozen model lagged November's drop in posting; chosen after
           seeing the backtest, so it is a hypothesis being tested on new weeks.

Rules (backtest Dec 13, 2026: 43 weeks, +4.9c/contract, both halves positive):
  * fair = 0.5 x model + 0.5 x last Kalshi trade (model alone if no trade in the last 3h)
  * quote a bid at fair - 7c and an offer at fair + 7c on every range (rounded away from fair)
  * no quotes on a range whose fair is below 3% or above 97%
  * pull all quotes for 30 minutes after any new post
  * after 85% of the week (Friday ~8:24pm ET): no new positions, only orders that reduce one
  * up to 5 contracts per fill, 25 per range; maker fee charged on every fill
  * a paper fill needs a real trade printing THROUGH our price while our quote was live
  * we stay a maker: a bid is never at/above the best offer, an offer never at/below the best bid
Safety switches (pull every quote): post feed silent for 15+ minutes; the feed's count for a recently
settled day differs from Kalshi's settlement by 2+ posts.
Read-only: public Kalshi data and the public Trump's Truth feed. Never signs in, never trades.
"""
import csv
import fcntl
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

import requests

API = "https://api.elections.kalshi.com/trade-api/v2"
WEEKLY, DAILY = "KXTRUTHSOCIAL", "KXTRUTHSOCIALD"
H_SPREAD, EDGE_LO, CLIP, CAP = 0.07, 0.03, 5, 25
W_MODEL, LAST_MAX_AGE_H = 0.5, 3
BURST_MIN, LATE_FRAC = 30, 0.85
FEED_STALE_MIN, COUNT_TOL = 15, 2
MAKER = 0.0175
TRUTH = pathlib.Path("data/truth")
STATE_T = pathlib.Path("/tmp/truth_state")
POST_FILES = [STATE_T / "tt_posts.csv", STATE_T / "tt_history.csv", TRUTH / "tt_posts.csv",
              TRUTH / "tt_history.csv", TRUTH / "posts.csv"]
OUT = pathlib.Path("data/paper_truth")
FAST_WORK = pathlib.Path("/tmp/paper_truth_m2")
FAST_PID = pathlib.Path("/tmp/paper_truth_fast.pid")
FAST_LOCK = pathlib.Path("/tmp/paper_truth_fast.lock")
FAST_HOURS = 5.6

QUOTE_COLS = ["ts", "event", "ticker", "range", "count_so_far", "model", "last", "fair", "bid", "ask",
              "bid_on", "ask_on", "pos", "pulled", "best_bid", "best_bid_size", "best_ask", "best_ask_size",
              "ahead_at_bid", "ahead_at_ask"]
FILL_COLS = ["trade_ts", "quote_ts", "event", "ticker", "range", "side", "price", "trade_price", "qty", "fee",
             "fair", "pos_after"]
PNL_COLS = ["event", "settled_ts", "result_range", "fills", "contracts", "held_at_settlement",
            "round_trip_share", "fees", "pnl", "pnl_per_contract"]


def ensure_deps():
    try:
        import numpy, pandas, scipy  # noqa: F401
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "numpy", "pandas", "scipy"], check=True)


def now_utc():
    return datetime.now(timezone.utc)


def ts(s):
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def get(path, params=None):
    for attempt in range(6):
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


def fee(p, c):
    return math.ceil(MAKER * c * p * (1 - p) * 100) / 100


def append_csv(path, cols, rows):
    if not rows:
        return
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        if new:
            w.writeheader()
        w.writerows(rows)


def read_csv(path):
    if not path.exists():
        return []
    with path.open() as f:
        return list(csv.DictReader(f))


def window(m):
    """Counting window [start, end) in ET from the market rules."""
    import pandas as pd
    rp = m.get("rules_primary", "")
    r = re.search(r"from (\w+ \d+, \d{4}) to (\w+ \d+, \d{4})", rp)
    if not r:
        return None
    a = pd.Timestamp(r.group(1)).tz_localize("America/New_York")
    b = pd.Timestamp(r.group(2)).tz_localize("America/New_York") + pd.Timedelta(days=1)
    return a, b


# ------------------------------------------------------------------ health checks
def feed_health(mode):
    rows = read_csv(STATE_T / "tt_polls.csv") or read_csv(TRUTH / "tt_polls.csv")
    ok = [r for r in rows if str(r["status"]) == "200" and (mode == "10" or r["mode"] == "2min")]
    if not ok:
        return None, "no successful feed poll yet"
    age = (now_utc() - ts(ok[-1]["ts"])).total_seconds() / 60
    return age, (f"feed silent for {age:.0f} min" if age > FEED_STALE_MIN else "")


def count_check(times, state):
    """Compare the feed's count with Kalshi's settlement for the last 3 settled daily events.
    Days are only checked once the feed has posts from before that day (full coverage)."""
    cache = state.setdefault("count_check", {})
    if cache.get("checked_at") and (now_utc() - ts(cache["checked_at"])).total_seconds() < 3600:
        return cache.get("problem", "")
    import pandas as pd
    evs = {}
    for m in paginate("/markets", "markets", {"series_ticker": DAILY, "status": "settled"}):
        if m.get("expiration_value") not in (None, ""):
            evs[m["event_ticker"]] = m
    first = times.min() if len(times) else None
    rows, problem = [], ""
    for ev in sorted(evs, key=lambda e: evs[e]["close_time"])[-3:]:
        m = evs[ev]
        r = re.search(r"on (\w+ \d+, \d{4})", m.get("rules_primary", ""))
        if not r or first is None:
            continue
        a = pd.Timestamp(r.group(1)).tz_localize("America/New_York")
        if first > a - pd.Timedelta(days=1):
            continue
        n = int(((times >= a) & (times < a + pd.Timedelta(days=1))).sum())
        try:
            v = int(m["expiration_value"])
        except ValueError:
            continue
        rows.append(f"{a.date()}: feed {n}, Kalshi {v}")
        if abs(n - v) >= COUNT_TOL:
            problem = f"feed count off on {a.date()} (feed {n}, Kalshi {v})"
    cache.update(checked_at=now_utc().isoformat(), problem=problem, detail="; ".join(rows))
    return problem


# ------------------------------------------------------------------ one refresh
def refresh(mode, R, d, params=None, label=None):
    ensure_deps()
    import numpy as np
    import pandas as pd
    import truth_model as TM

    d.mkdir(parents=True, exist_ok=True)
    sf = d / "state.json"
    state = json.loads(sf.read_text()) if sf.exists() else {}
    for k in ("pos", "cash", "fees", "contracts", "fills", "last_trade", "live", "events"):
        state.setdefault(k, {})
    NOW = now_utc()
    now_et = pd.Timestamp(NOW).tz_convert("America/New_York")
    times = TM.load_times(POST_FILES)
    model = TM.Model(times, **(params or TM.PARAMS))

    # markets: open weekly events, plus any event we still hold positions in
    open_ms = list(paginate("/markets", "markets", {"series_ticker": WEEKLY, "status": "open"}))
    held_events = {e for e in state["events"]}
    by_ev = {}
    for m in open_ms:
        by_ev.setdefault(m["event_ticker"], []).append(m)
    for ev in held_events - set(by_ev):
        ms = list(paginate("/markets", "markets", {"event_ticker": ev}))
        if ms:
            by_ev[ev] = ms

    # 1) paper fills from trades since the last check, against the quote that was live
    new_fills = []
    for ev, ms in by_ev.items():
        for m in ms:
            tk = m["ticker"]
            since = state["last_trade"].get(tk, {}).get("cursor_ts") or (NOW - timedelta(hours=LAST_MAX_AGE_H)).isoformat()
            trades = list(paginate("/markets/trades", "trades", {"ticker": tk, "min_ts": int(ts(since).timestamp())}))
            trades.sort(key=lambda t: t["created_time"])
            live = state["live"].get(tk)
            for t in trades:
                tt = t["created_time"]
                if tt <= since:
                    continue
                px = float(t.get("yes_price_dollars") or 0)
                state["last_trade"][tk] = dict(price=px, ts=tt, cursor_ts=tt)
                if not live or not (live["ts"] <= tt <= live["valid_until"]):
                    continue
                pos = state["pos"].get(tk, 0.0)
                q = float(t.get("count_fp") or t.get("count") or 0)
                if t.get("taker_side") == "yes" and live["ask_on"] and px > live["ask"]:
                    c = min(q, CLIP, CAP + pos)
                    if live.get("reduce_only"):
                        c = min(c, max(pos, 0))
                    side, price, sign = "sell", live["ask"], -1
                elif t.get("taker_side") == "no" and live["bid_on"] and px < live["bid"]:
                    c = min(q, CLIP, CAP - pos)
                    if live.get("reduce_only"):
                        c = min(c, max(-pos, 0))
                    side, price, sign = "buy", live["bid"], 1
                else:
                    continue
                if c <= 0:
                    continue
                f = fee(price, c)
                state["pos"][tk] = pos + sign * c
                state["cash"][ev] = state["cash"].get(ev, 0.0) - sign * c * price - f
                state["fees"][ev] = state["fees"].get(ev, 0.0) + f
                state["contracts"][ev] = state["contracts"].get(ev, 0.0) + c
                state["fills"][ev] = state["fills"].get(ev, 0) + 1
                state["events"][ev] = True
                new_fills.append(dict(trade_ts=tt, quote_ts=live["ts"], event=ev, ticker=tk,
                                      range=m.get("yes_sub_title", ""), side=side, price=price, trade_price=px,
                                      qty=c, fee=f, fair=live["fair"], pos_after=state["pos"][tk]))
    append_csv(d / "fills.csv", FILL_COLS, new_fills)

    # 2) settle finished events
    pnl_rows = []
    for ev in list(state["events"]):
        ms = by_ev.get(ev, [])
        if not ms or not all(m.get("result") in ("yes", "no") for m in ms):
            continue
        cash = state["cash"].get(ev, 0.0)
        held = 0.0
        for m in ms:
            p = state["pos"].pop(m["ticker"], 0.0)
            cash += p * (1.0 if m["result"] == "yes" else 0.0)
            held += abs(p)
        ct = state["contracts"].pop(ev, 0.0)
        pnl_rows.append(dict(event=ev, settled_ts=NOW.isoformat(),
                             result_range=next((m.get("yes_sub_title") for m in ms if m["result"] == "yes"), ""),
                             fills=state["fills"].pop(ev, 0), contracts=ct, held_at_settlement=held,
                             round_trip_share=round(1 - held / ct, 3) if ct else "",
                             fees=round(state["fees"].pop(ev, 0.0), 2), pnl=round(cash, 2),
                             pnl_per_contract=round(cash / ct, 4) if ct else ""))
        state["cash"].pop(ev, None)
        state["events"].pop(ev, None)
    append_csv(d / "pnl_by_event.csv", PNL_COLS, pnl_rows)

    # 3) safety switches
    feed_age, feed_problem = feed_health(mode)
    try:
        count_problem = count_check(times, state)
    except Exception as e:
        count_problem = ""
        print("count check failed:", e)
    known = NOW.timestamp()
    burst = int(((times >= pd.Timestamp(known - BURST_MIN * 60, unit="s", tz="UTC")) &
                 (times <= pd.Timestamp(known, unit="s", tz="UTC"))).sum())
    pull_all = feed_problem or count_problem or (f"{burst} new post(s) in the last {BURST_MIN} min" if burst else "")

    # 4) new quotes
    quotes, state["live"] = [], {}
    for ev, ms in by_ev.items():
        if not any(m.get("status") in ("active", "open") for m in ms):
            continue
        w = window(ms[0])
        if not w or now_et >= w[1]:
            continue
        start, end = w
        pmf, n_sofar, mu = model.dist(start, end, max(now_et, start))
        frac = (now_et - start) / (end - start)
        reduce_only = frac > LATE_FRAC
        for m in ms:
            tk = m["ticker"]
            qm = float(TM.bracket_prob(pmf, m))
            lt = state["last_trade"].get(tk)
            last = lt["price"] if lt and (NOW - ts(lt["ts"])).total_seconds() < LAST_MAX_AGE_H * 3600 else None
            fair = qm if last is None else W_MODEL * qm + (1 - W_MODEL) * last
            pos = state["pos"].get(tk, 0.0)
            bid = math.floor((fair - H_SPREAD) * 100) / 100
            ask = math.ceil((fair + H_SPREAD) * 100) / 100
            pulled = pull_all or ("fair outside 3-97%" if fair < EDGE_LO or fair > 1 - EDGE_LO else "")
            bid_on = not pulled and bid > 0 and pos < CAP and (not reduce_only or pos < 0)
            ask_on = not pulled and ask < 1 and pos > -CAP and (not reduce_only or pos > 0)
            if reduce_only and not pulled and not (bid_on or ask_on):
                pulled = "late in week: reduce only"
            try:
                ob = get(f"/markets/{tk}/orderbook").get("orderbook_fp", {})
                yes = sorted(((float(p), float(c)) for p, c in ob.get("yes_dollars") or []), reverse=True)
                asks = sorted((round(1 - float(p), 2), float(c)) for p, c in ob.get("no_dollars") or [])
            except Exception:
                yes, asks = [], []
            bb, bbs = (yes[0] if yes else ("", ""))
            ba, bas = (asks[0] if asks else ("", ""))
            # stay a maker: never bid at/above the best offer or offer at/below the best bid
            if ba != "" and bid >= ba:
                bid = round(ba - 0.01, 2)
            if bb != "" and ask <= bb:
                ask = round(bb + 0.01, 2)
            bid_on = bid_on and bid > 0
            ask_on = ask_on and ask < 1
            quotes.append(dict(ts=NOW.isoformat(), event=ev, ticker=tk, range=m.get("yes_sub_title", ""),
                               count_so_far=n_sofar, model=round(qm, 4), last=last, fair=round(fair, 4),
                               bid=bid, ask=ask, bid_on=int(bid_on), ask_on=int(ask_on), pos=pos,
                               pulled=pulled, best_bid=bb, best_bid_size=bbs, best_ask=ba, best_ask_size=bas,
                               ahead_at_bid=sum(c for p, c in yes if p >= bid - 1e-9),
                               ahead_at_ask=sum(c for p, c in asks if p <= ask + 1e-9)))
            state["live"][tk] = dict(ts=NOW.isoformat(), valid_until=(NOW + timedelta(minutes=R + 5)).isoformat(),
                                     bid=bid, ask=ask, bid_on=bid_on, ask_on=ask_on, fair=fair,
                                     reduce_only=reduce_only)
    append_csv(d / "quotes.csv", QUOTE_COLS, quotes)
    state["last_run"] = NOW.isoformat()
    state["health"] = dict(feed_age_min=None if feed_age is None else round(feed_age, 1), feed_problem=feed_problem,
                           count_problem=count_problem, count_detail=state["count_check"].get("detail", ""),
                           posts_last_30min=burst)
    sf.write_text(json.dumps(state, indent=1, sort_keys=True))
    write_summary(label or f"{mode}-minute version", d, state, quotes, by_ev, times)
    return len(quotes), len(new_fills)


# ------------------------------------------------------------------ scorecard
def feed_delays():
    import pandas as pd
    rows = read_csv(STATE_T / "tt_posts.csv") or read_csv(TRUTH / "tt_posts.csv")
    out = {}
    for col in ("first_seen_2", "first_seen_10"):
        dl = []
        for r in rows:
            v = r.get(col) or ""
            if v and v != "backfill":
                dl.append((ts(v) - ts(r["created_at"])).total_seconds() / 60)
        if dl:
            s = pd.Series(dl)
            out[col] = f"{len(dl)} posts: median {s.median():.1f} min, 90th pct {s.quantile(0.9):.1f} min, max {s.max():.1f} min"
        else:
            out[col] = "no new posts seen yet"
    return out


def write_summary(label, d, state, quotes, by_ev, times):
    pnl = read_csv(d / "pnl_by_event.csv")
    tot = sum(float(r["pnl"]) for r in pnl)
    ct = sum(float(r["contracts"]) for r in pnl)
    held = sum(float(r["held_at_settlement"]) for r in pnl)
    h = state["health"]
    dl = feed_delays()
    L = [f"# Truth Social weekly paper market-making - {label}", "",
         f"_Updated {now_utc():%Y-%m-%d %H:%M} UTC. Paper only: nothing is traded._", "",
         "Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; "
         "no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.", "",
         "## Settled weeks", "",
         f"**{len(pnl)} weeks, {ct:.0f} contracts, P&L ${tot:.2f}"
         + (f" ({tot / ct * 100:.1f}c per contract), round trips {1 - held / ct:.0%}**" if ct else "**"),
         "Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, "
         "67% of weeks profitable, ~57% round trips. Expect live results to come in lower.", "",
         "| week | result | fills | contracts | round trips | P&L |", "|---|---|---|---|---|---|"]
    for r in pnl[::-1][:20]:
        L.append(f"| {r['event']} | {r['result_range']} | {r['fills']} | {float(r['contracts']):.0f} | "
                 f"{r['round_trip_share']} | ${float(r['pnl']):.2f} |")
    L += ["", "## Open positions (marked at current fair value)", ""]
    fair = {q["ticker"]: q["fair"] for q in quotes}
    rows = [(tk, p) for tk, p in state["pos"].items() if p]
    if rows:
        L += ["| range | position | fair now |", "|---|---|---|"]
        for tk, p in sorted(rows):
            L.append(f"| {tk} | {p:+.0f} | {fair.get(tk, '?')} |")
        mtm = sum(state["cash"].values()) + sum(p * float(fair.get(tk, 0) or 0) for tk, p in rows)
        L.append(f"\nOpen weeks marked to fair: ${mtm:.2f}")
    else:
        L.append("None.")
    L += ["", "## Health", "",
          f"- Feed: last good poll {h['feed_age_min']} min ago {('- ' + h['feed_problem']) if h['feed_problem'] else '(ok)'}",
          f"- Count check vs Kalshi daily settlements: {h['count_problem'] or 'ok'} ({h['count_detail'] or 'not enough feed history yet'})",
          f"- Posts in the last 30 min: {h['posts_last_30min']}",
          f"- Feed delay (2-minute poller): {dl['first_seen_2']}",
          f"- Feed delay (10-minute poller): {dl['first_seen_10']}",
          f"- Posts known to the model: {len(times)} (latest {times.max() if len(times) else 'none'})", "",
          "## Quotes this refresh", ""]
    if quotes:
        L += ["| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |",
              "|---|---|---|---|---|---|---|---|---|"]
        for q in quotes:
            b = f"{q['bid']:.2f}" if q["bid_on"] else "-"
            a = f"{q['ask']:.2f}" if q["ask_on"] else "-"
            L.append(f"| {q['range']} | {q['count_so_far']} | {q['model']:.3f} | {q['last'] if q['last'] is not None else '-'} | "
                     f"{q['fair']:.3f} | {b} | {a} | {q['best_bid']}/{q['best_ask']} | {q['pulled']} |")
    else:
        L.append("No open weekly markets.")
    (d / "summary.md").write_text("\n".join(L) + "\n")


# ------------------------------------------------------------------ entry points
def main_10():
    nq, nf = refresh("10", 10, OUT / "m10")
    print(f"truth paper m10: {nq} quotes, {nf} new fills")
    try:
        import truth_model as TM
        nq, nf = refresh("10", 10, OUT / "m10_h4", params=dict(TM.PARAMS, H=4.0),
                         label="10-minute version, faster-adapting model (half-life 4 days)")
        print(f"truth paper m10_h4: {nq} quotes, {nf} new fills")
    except Exception as e:
        print("truth paper m10_h4 failed:", e)


def fast_loop():
    end = time.time() + FAST_HOURS * 3600
    while time.time() < end:
        start = time.time()
        try:
            with open(FAST_LOCK, "w") as lk:
                fcntl.flock(lk, fcntl.LOCK_EX)
                if not FAST_WORK.exists() and (OUT / "m2").exists():
                    shutil.copytree(OUT / "m2", FAST_WORK)
                nq, nf = refresh("2", 2, FAST_WORK)
            print(f"{now_utc():%H:%M:%S} m2: {nq} quotes, {nf} fills", flush=True)
        except Exception as e:
            print("m2 refresh failed:", repr(e), flush=True)
        time.sleep(max(5, 120 - (time.time() - start)))


def maybe_launch_fast():
    if FAST_PID.exists():
        try:
            os.kill(int(FAST_PID.read_text()), 0)
            return
        except Exception:
            pass
    p = subprocess.Popen([sys.executable, "-c", "import paper_truth; paper_truth.fast_loop()"],
                         stdout=open("/tmp/paper_truth_fast.log", "a"), stderr=subprocess.STDOUT,
                         start_new_session=True)
    FAST_PID.write_text(str(p.pid))


def publish_fast():
    """Copy the 2-minute version's files into the repo (only during the job's own step)."""
    if not FAST_WORK.exists():
        return
    with open(FAST_LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        dst = OUT / "m2"
        dst.mkdir(parents=True, exist_ok=True)
        for f in FAST_WORK.iterdir():
            if f.is_file():
                shutil.copy(f, dst / f.name)
