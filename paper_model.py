"""
Paper strategy B for Netflix #2 markets - runs alongside the original rule (paper_netflix.py) for comparison.
Read-only public data; never trades.

Rule (Dec 12 backtest: beat the original rule's dollars in both halves, +22-23%):
  * First 48h after each #2 event opens (all listed titles).
  * Fair P(#2) from netflix_model.p2_with_p1: chart + views forecast + Wikipedia + title flags + the #1 market's
    live prices, recomputed every run.
  * Offer to SELL Yes at the market mid + 2c (never at or below the best bid) - only where the model's fair is
    at least 5c BELOW that offer. Never bid.
  * Fill = a real trade where the taker bought Yes above our offer while it was live (<= 30 min old);
    min(size, 5) contracts, at most 25 per title (same sizes as the original rule).
Files: data/paper_model/quotes.csv, fills.csv, pnl_by_event.csv, summary.md, state.json
"""
import csv, json, math, pathlib
from datetime import datetime, timedelta, timezone
import pandas as pd
import netflix_model as NM

WINDOW_H, EDGE, OFFER_OVER_MID = 48, 0.05, 0.02
CLIP, POS_CAP, MAKER_RATE, QUOTE_MAX_AGE_MIN = 5, 25, 0.0175, 30
P = pathlib.Path("data/paper_model"); P.mkdir(parents=True, exist_ok=True)
NOW = datetime.now(timezone.utc)
QC = ["ts", "event", "ticker", "title", "bid", "ask", "mid", "model_fair", "offer", "hours_since_open"]
FC = ["trade_ts", "event", "ticker", "title", "offer", "model_fair", "trade_price", "qty", "fee"]
PC = ["event", "settled_ts", "winner", "fills", "contracts", "pnl", "pnl_per_contract"]


def rd(n): f = P / n; return list(csv.DictReader(open(f))) if f.exists() else []


def ap(n, cols, rows):
    if not rows: return
    f = P / n; new = not f.exists()
    with open(f, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); new and w.writeheader(); w.writerows(rows)


def ts(s): return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def fee(p, c): return math.ceil(MAKER_RATE * c * p * (1 - p) * 100) / 100


def run(all_open, all_settled, price, paginate):
    st = json.loads((P / "state.json").read_text()) if (P / "state.json").exists() else {"last_trade_ts": {}}
    params = json.loads(pathlib.Path("model_params.json").read_text())
    data, quotes = None, []
    for ev, ms in all_open.items():
        if "RUNNERUP" not in ev: continue
        opened = min(ts(m["created_time"]) for m in ms); age_h = (NOW - opened).total_seconds() / 3600
        if age_h > WINDOW_H: continue
        cat = "TV" if "SHOW" in ev else "Films"
        week = pd.Timestamp(datetime.strptime(ev.split("-")[1], "%y%b%d")) - pd.Timedelta(days=1)
        ev1 = ev.replace("RUNNERUP", "")
        p1_last = {(m.get("yes_sub_title") or "").strip(): price(m, "last_price") for m in all_open.get(ev1, [])}
        titles = sorted({(m.get("yes_sub_title") or "").strip() for e, mm in all_open.items()
                         if e in (ev, ev1) for m in mm} - {""})
        data = data or NM.Data()
        fair = NM.p2_with_p1(data, params, cat, week, titles, pd.Timestamp(NOW), p1_last)
        for m in ms:
            t = (m.get("yes_sub_title") or "").strip(); bid, ask = price(m, "yes_bid"), price(m, "yes_ask")
            if bid is None or ask is None or ask <= 0 or t not in fair: continue
            mid = (bid + ask) / 2
            offer = min(max(math.ceil((mid + OFFER_OVER_MID) * 100 - 1e-9) / 100, round(bid + 0.01, 2)), 0.99)
            if fair[t] > offer - EDGE: continue                       # model doesn't see this title as overpriced
            quotes.append(dict(ts=NOW.isoformat(), event=ev, ticker=m["ticker"], title=t, bid=bid, ask=ask, mid=round(mid, 4),
                               model_fair=round(fair[t], 4), offer=offer, hours_since_open=round(age_h, 1)))
    ap("quotes.csv", QC, quotes)
    # fills against the offer that was live when each trade happened
    qs_all = rd("quotes.csv"); fills = rd("fills.csv")
    pos = {}
    for f in fills: pos[f["ticker"]] = pos.get(f["ticker"], 0) + float(f["qty"])
    byt = {}
    for q in qs_all: byt.setdefault(q["ticker"], []).append(q)
    new = []
    for tk, qs in byt.items():
        qs.sort(key=lambda q: q["ts"])
        if ts(qs[-1]["ts"]) < NOW - timedelta(hours=WINDOW_H + 2): continue
        since = st["last_trade_ts"].get(tk, qs[0]["ts"]); latest = since
        trades = sorted(paginate("/markets/trades", "trades", {"ticker": tk, "min_ts": int(ts(since).timestamp())}),
                        key=lambda t: t["created_time"])
        for t in trades:
            tt = t["created_time"]
            if tt <= since: continue
            latest = max(latest, tt)
            live = [q for q in qs if q["ts"] <= tt]
            if not live: continue
            q = live[-1]
            if (ts(tt) - ts(q["ts"])).total_seconds() / 60 > QUOTE_MAX_AGE_MIN: continue
            tp = price(t, "yes_price")
            if t.get("taker_side") != "yes" or tp is None or tp <= float(q["offer"]): continue
            c = min(float(t.get("count_fp") or t.get("count") or 0), CLIP, POS_CAP - pos.get(tk, 0))
            if c <= 0: continue
            pos[tk] = pos.get(tk, 0) + c; px = float(q["offer"])
            new.append(dict(trade_ts=tt, event=q["event"], ticker=tk, title=q["title"], offer=px, model_fair=q["model_fair"],
                            trade_price=tp, qty=c, fee=fee(px, c)))
        st["last_trade_ts"][tk] = latest
    ap("fills.csv", FC, new)
    # settle
    fills = rd("fills.csv"); done = {r["event"] for r in rd("pnl_by_event.csv")}; rows = []
    for ev in sorted({f["event"] for f in fills} - done):
        ms = all_settled.get(ev)
        if not ms: continue
        res = {m["ticker"]: m.get("result") for m in ms}
        win = next((m.get("yes_sub_title") for m in ms if m.get("result") == "yes"), "")
        pnl = ctr = n = 0.0
        for f in fills:
            if f["event"] != ev: continue
            px, q = float(f["offer"]), float(f["qty"])
            pnl += q * (-(1 - px) if res.get(f["ticker"]) == "yes" else px) - float(f["fee"]); ctr += q; n += 1
        rows.append(dict(event=ev, settled_ts=NOW.isoformat(), winner=win, fills=int(n), contracts=ctr, pnl=round(pnl, 2),
                         pnl_per_contract=round(pnl / ctr, 4) if ctr else 0))
    ap("pnl_by_event.csv", PC, rows)
    (P / "state.json").write_text(json.dumps(st, indent=1, sort_keys=True))
    summary(quotes)
    return len(quotes), len(new)


def summary(quotes):
    pnl = rd("pnl_by_event.csv"); fills = rd("fills.csv")
    tot = sum(float(r["pnl"]) for r in pnl); ctr = sum(float(r["contracts"]) for r in pnl)
    a = {r["event"]: float(r["pnl"]) for r in csv.DictReader(open("data/pnl_by_event.csv"))} if pathlib.Path("data/pnl_by_event.csv").exists() else {}
    L = ["# Netflix #2 paper strategy B (model-checked offers) - scorecard", "",
         f"_Updated {NOW:%Y-%m-%d %H:%M} UTC. Paper only. Compare with data/summary.md (original rule)._", "",
         f"Rule: first {WINDOW_H}h; offer Yes at mid+{OFFER_OVER_MID*100:.0f}c only where the model's fair is {EDGE*100:.0f}c+ below the offer; "
         f"{CLIP}/fill, {POS_CAP}/title; never bid.", "",
         f"**Settled: {len(pnl)} events, {ctr:.0f} contracts, P&L ${tot:.2f}" + (f" ({tot/ctr*100:.1f}c/contract)**" if ctr else "**"),
         f"Profitable events: {sum(float(r['pnl']) > 0 for r in pnl)} of {len(pnl)}", "",
         "Backtest (Dec 12): train $1,292 vs original $1,055; test $1,222 vs original $991.", "",
         "| event | winner | B fills | B contracts | B P&L | original rule P&L |", "|---|---|---|---|---|---|"]
    for r in pnl[-20:][::-1]:
        o = a.get(r["event"]); L.append(f"| {r['event']} | {r['winner']} | {r['fills']} | {float(r['contracts']):.0f} | ${float(r['pnl']):.2f} | {'' if o is None else f'${o:.2f}'} |")
    L += ["", f"Open fills (unsettled): {sum(1 for f in fills if f['event'] not in {r['event'] for r in pnl})}", "", "## Offers posted this run", ""]
    if quotes:
        L += ["| title | market bid/ask | model fair | our offer | hours since open |", "|---|---|---|---|---|"]
        for q in sorted(quotes, key=lambda q: -q["mid"]):
            L.append(f"| {q['title']} | {q['bid']:.2f} / {q['ask']:.2f} | {q['model_fair']:.2f} | {q['offer']:.2f} | {q['hours_since_open']} |")
    else:
        L.append(f"None (outside the first {WINDOW_H}h, or the model sees no overpriced titles).")
    (P / "summary.md").write_text("\n".join(L) + "\n")
