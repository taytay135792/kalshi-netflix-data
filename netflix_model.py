"""
Shadow pricing model for Kalshi's Netflix #1 / #2 markets (paper research only - it never trades).

For each new weekly event it prices every listed title ONCE, using only what was public when the market
opened, and records the model's P(#1) and P(#2) next to the market's prices so the model can be judged on
weeks it has never seen.

Model (fitted Dec 12, 2026 on Dec 2025 - Dec 2026; see model_params.json):
  rank-ordered logit over the listed titles + an 'other' title, with features
  * last week's and the week before's US chart (rank, in/out), global views and their change, weeks on chart,
    whether the title is new to the US chart                                   ('chart' features)
  * a views forecast for this week: last week's global views + the usual change for its category, language and
    weeks on chart; new seasons from the previous season's debut; otherwise a typical debut ('views')
  * non-English flag; Wikipedia page views this week so far / last week ('wiki', #2 model only)
P(#1) comes from the chart+views model, P(#2) from the chart+views+wiki model (each was better on test weeks).

Writes data/model/prices_at_open.csv (one row per title per event) and data/model/market_24h.csv
(market prices ~24h after open, for scoring), and data/model/scorecard.md once events settle.
"""
import csv, difflib, json, math, pathlib, re, subprocess, sys
from datetime import datetime, timedelta, timezone
try:
    import numpy as np, pandas as pd
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "numpy", "pandas"], check=True)
    import numpy as np, pandas as pd

D = pathlib.Path("data"); M = D / "model"
NOW = datetime.now(timezone.utc)
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", str(s).lower().replace("&", "and")).strip()
base = lambda t: re.sub(r"[:\s]*(season|part|volume|limited series|book|chapter|collection)\b.*$", "", str(t), flags=re.I).strip(" :-")
X_CHART = ["in1", "lr1", "in2", "lr2", "lv1", "hasv", "grow", "lwks", "new"]


class Data:
    def __init__(self, root=D):
        c = pd.read_csv(root / "all-weeks-countries.tsv", sep="\t"); us = c[c.country_iso2 == "US"].copy()
        us["key"] = pd.Series(np.where(us.season_title.notna(), us.season_title, us.show_title), index=us.index).map(norm)
        us["alt"] = us.show_title.map(norm); us["cat"] = np.where(us.category.str.startswith("TV"), "TV", "Films")
        us["week"] = pd.to_datetime(us.week)
        g = pd.read_csv(root / "all-weeks-global.tsv", sep="\t")
        g["key"] = pd.Series(np.where(g.season_title.fillna("N/A") != "N/A", g.season_title, g.show_title), index=g.index).map(norm)
        g["cat"] = np.where(g.category.str.startswith("TV"), "TV", "Films"); g["week"] = pd.to_datetime(g.week)
        g["lang"] = np.where(g.category.str.contains("Non-English"), "NE", "EN"); g["show"] = g.show_title.map(norm)
        g["snum"] = g.season_title.str.extract(r"Season (\d+)", expand=False).astype(float)
        self.us, self.g = us, g
        self.usr = us.groupby(["cat", "week", "key"]).weekly_rank.min().to_dict()
        self.first_us = us.groupby(["cat", "key"]).week.min().to_dict()
        self.us_weeks = us.groupby(["cat", "key"]).week.apply(sorted).to_dict()
        self.gv = g.groupby(["cat", "week", "key"]).weekly_views.max().to_dict()
        gv = g[g.weekly_views.notna()].copy(); gv["lv"] = np.log(gv.weekly_views); self.gvv = gv
        self.lv = gv.set_index(["cat", "key", "week"]).lv.to_dict()
        self.cwk = gv.set_index(["cat", "key", "week"]).cumulative_weeks_in_top_10.to_dict()
        self.lang = g.groupby(["cat", "key"]).lang.first().to_dict()
        self.gkeys = {k: set(g[g["cat"] == k].key) for k in ("TV", "Films")}
        self.alias = {k: {**{x: x for x in us[us["cat"] == k].key}, **dict(zip(us[us["cat"] == k].alt, us[us["cat"] == k].key))} for k in ("TV", "Films")}
        self._tables = {}
        self.wiki, self.art = {}, {}
        try:
            amap = pd.read_csv(root / "wiki" / "article_map.csv"); self.art = dict(zip(amap.title, amap.article))
            pv = pd.read_csv(root / "wiki" / "pageviews.csv", dtype={"date": str}); pv["date"] = pd.to_datetime(pv.date, format="%Y%m%d", utc=True)
            self.wiki = {a: s.set_index("date").views for a, s in pv.groupby("article")}
        except Exception as e:
            print("model: no wiki data", e)

    def us_key(self, cat, title):
        al, k = self.alias[cat], norm(title)
        if k in al: return al[k]
        for a, v in al.items():
            if len(k) >= 6 and len(a) >= 6 and (a.startswith(k) or k.startswith(a)): return v
        m = difflib.get_close_matches(k, list(al), 1, 0.8)
        return al[m[0]] if m else k

    def g_key(self, cat, title, ukey):
        for k in (ukey, norm(title)):
            if k in self.gkeys[cat]: return k
        b = norm(base(title))
        m = [k for k in self.gkeys[cat] if k == b or k.startswith(b + " season") or k.startswith(b + " limited")]
        return m[0] if len(m) == 1 else None

    def tables(self, upto):
        if upto in self._tables: return self._tables[upto]
        d = self.gvv[self.gvv.week <= upto].sort_values("week").copy()
        d["plv"] = d.groupby(["cat", "key"]).lv.shift(); d["pw"] = d.groupby(["cat", "key"]).week.shift()
        d = d[(d.week - d.pw) == pd.Timedelta(days=7)]
        d["wk"] = (d.cumulative_weeks_in_top_10 - 1).clip(1, 6); d["chg"] = d.lv - d.plv
        dec = d.groupby(["cat", "lang", "wk"]).chg.median()
        db = self.gvv[(self.gvv.week <= upto) & (self.gvv.cumulative_weeks_in_top_10 == 1)]
        pri = db.groupby(["cat", "lang"]).lv.mean()
        s = db.dropna(subset=["snum"]); first = {(r.show, r.snum): r.lv for r in s.itertuples()}
        s = s.assign(prev=[first.get((sh, n - 1)) for sh, n in zip(s.show, s.snum)]).dropna(subset=["prev"])
        b = np.polyfit(s.prev, s.lv, 1) if len(s) > 20 else np.array([1.0, 0.0])
        self._tables[upto] = (dec, pri, b, first)
        return self._tables[upto]

    def wiki_feats(self, title, week, as_of):
        s = self.wiki.get(self.art.get(title)) if isinstance(self.art.get(title), str) else None
        if s is None: return np.nan, np.nan
        we = pd.Timestamp(week).tz_localize("UTC"); ws = we - pd.Timedelta(days=6)
        cur = s[(s.index >= ws) & (s.index + pd.Timedelta(hours=27) <= as_of)]
        prev = s[(s.index >= ws - pd.Timedelta(days=7)) & (s.index < ws)]
        return (np.log1p(cur.mean()) if len(cur) else np.nan), (np.log1p(prev.mean()) if len(prev) else np.nan)

    def features(self, cat, week, titles, as_of):
        """week = Sunday the chart week ends; titles = all listed titles (#1 and #2 events) for that category."""
        week = pd.Timestamp(week); w1, w2 = week - pd.Timedelta(days=7), week - pd.Timedelta(days=14)
        dec, pri, b, first = self.tables(w1)
        rows = []
        for t in titles:
            k = self.us_key(cat, t)
            r1, r2 = self.usr.get((cat, w1, k)), self.usr.get((cat, w2, k))
            v1, v2 = self.gv.get((cat, w1, k)), self.gv.get((cat, w2, k))
            fu = self.first_us.get((cat, k)); seen = fu is not None and fu <= w1
            wks = sum(1 for x in self.us_weeks.get((cat, k), []) if x <= w1) if seen else 0
            ok = lambda v: v is not None and v == v
            f = dict(in1=float(r1 is not None), lr1=-math.log(r1) if r1 else 0., in2=float(r2 is not None), lr2=-math.log(r2) if r2 else 0.,
                     lv1=math.log(v1) - 15 if ok(v1) else 0., hasv=float(ok(v1)), grow=math.log(v1 / v2) if ok(v1) and ok(v2) else 0.,
                     lwks=math.log1p(wks), new=float(not seen))
            gk = self.g_key(cat, t, k); lang = self.lang.get((cat, gk), "EN") if gk else "EN"
            l1 = self.lv.get((cat, gk, w1)) if gk else None
            if l1 is not None:
                wkn = int(min(max(self.cwk.get((cat, gk, w1), 1), 1), 6)); mu = l1 + dec.get((cat, lang, wkn), -0.3)
            else:
                sn = re.search(r"season (\d+)", t.lower()); pdeb = first.get((norm(base(t)), float(sn.group(1)) - 1)) if sn else None
                mu = np.polyval(b, pdeb) if pdeb is not None else pri.get((cat, lang), pri.mean())
            wc, wp = self.wiki_feats(t, week, as_of)
            rows.append(dict(f, mu=mu, ne=1.0 if lang == "NE" else 0.0, wc=wc, wp=wp))
        F = pd.DataFrame(rows)
        F["mu"] = F.mu - F.mu.mean()
        for c in ("wc", "wp"):
            h = F[c].notna(); F[c] = np.where(h, F[c] - (F.loc[h, c].mean() if h.any() else 0), 0.0)
        F["hw"] = (~pd.isna([self.wiki_feats(t, week, as_of)[0] for t in titles])).astype(float)
        X1 = F[X_CHART + ["mu", "ne"]].values
        X2 = F[X_CHART + ["mu", "ne", "wc", "wp", "hw"]].values
        return X1, X2


def strengths(th, X, cat):
    k = X.shape[1]; return np.append(X @ th[:k], th[k] + (th[k + 1] if cat == "TV" else 0))


def p12(s):
    e = np.exp(s - s.max()); S = e.sum(); p1 = e / S
    p2 = np.array([sum(p1[j] * e[i] / (S - e[j]) for j in range(len(e)) if j != i) for i in range(len(e))])
    return p1, p2


def price_week(data, params, cat, week, titles, as_of):
    X1, X2 = data.features(cat, week, titles, as_of)
    p1, _ = p12(strengths(np.array(params["m1"]), X1, cat))
    _, p2 = p12(strengths(np.array(params["m2"]), X2, cat))
    return {t: (round(float(p1[i]), 4), round(float(p2[i]), 4)) for i, t in enumerate(titles)}


# ----------------------------------------------------------------- live shadow pricing
def run(open_events, get_price):
    """open_events: {event_ticker: [market dicts with series, yes_sub_title, created_time, yes_bid/ask]} for all 4 series."""
    M.mkdir(parents=True, exist_ok=True)
    params = json.loads(pathlib.Path("model_params.json").read_text())
    done = {(r["event"], r["ticker"]) for r in csv.DictReader(open(M / "prices_at_open.csv"))} if (M / "prices_at_open.csv").exists() else set()
    groups = {}
    for ev, ms in open_events.items():
        cat = "TV" if "SHOW" in ev else "Films"
        week = pd.Timestamp(datetime.strptime(ev.split("-")[1], "%y%b%d")) - pd.Timedelta(days=1)
        groups.setdefault((cat, week), []).append((ev, ms))
    data, new_rows, mkt_rows = None, [], []
    for (cat, week), evs in groups.items():
        opened = min(datetime.fromisoformat(m["created_time"].replace("Z", "+00:00")) for _, ms in evs for m in ms)
        age_h = (NOW - opened).total_seconds() / 3600
        todo = [(ev, m) for ev, ms in evs for m in ms if (ev, m["ticker"]) not in done]
        if todo and age_h <= 26:
            data = data or Data()
            titles = sorted({(m.get("yes_sub_title") or "").strip() for _, ms in evs for m in ms} - {""})
            pr = price_week(data, params, cat, week, titles, pd.Timestamp(opened))
            for ev, m in todo:
                t = (m.get("yes_sub_title") or "").strip(); rk = 2 if "RUNNERUP" in ev else 1
                bid, ask = get_price(m, "yes_bid"), get_price(m, "yes_ask")
                new_rows.append(dict(priced_ts=NOW.isoformat(), event=ev, ticker=m["ticker"], title=t, rank=rk, hours_since_open=round(age_h, 1),
                                     model_p=pr.get(t, (None, None))[rk - 1], mkt_bid=bid, mkt_ask=ask))
        if 23 <= age_h <= 25.5:   # market snapshot ~24h after open, for scoring
            for ev, ms in evs:
                for m in ms:
                    mkt_rows.append(dict(ts=NOW.isoformat(), event=ev, ticker=m["ticker"], title=(m.get("yes_sub_title") or "").strip(),
                                         hours_since_open=round(age_h, 1), bid=get_price(m, "yes_bid"), ask=get_price(m, "yes_ask")))
    for name, rows in (("prices_at_open.csv", new_rows), ("market_24h.csv", mkt_rows)):
        if rows:
            f = M / name; new = not f.exists()
            with open(f, "a", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); new and w.writeheader(); w.writerows(rows)
    return len(new_rows)


def scorecard(settled_events):
    """Log loss of model vs market (~24h after open) on settled events."""
    if not (M / "prices_at_open.csv").exists(): return
    P = pd.read_csv(M / "prices_at_open.csv"); K = pd.read_csv(M / "market_24h.csv") if (M / "market_24h.csv").exists() else pd.DataFrame()
    rows = []
    for ev, d in P.groupby("event"):
        ms = settled_events.get(ev)
        if not ms: continue
        win = {m["ticker"] for m in ms if m.get("result") == "yes"}
        wt = d[d.ticker.isin(win)]
        if wt.empty: continue
        pm = float(wt.model_p.iloc[0])
        km = K[K.event == ev].sort_values("ts").groupby("ticker").last() if len(K) else pd.DataFrame()
        pk = None
        if len(km):
            mid = ((km.bid.fillna(0) + km.ask.fillna(1)) / 2).clip(0.01, 0.99); mid = mid / max(mid.sum(), 1)
            pk = float(mid.get(wt.ticker.iloc[0], 0.01))
        rows.append(dict(event=ev, winner=wt.title.iloc[0], model_p=pm, market_p_24h=pk,
                         ll_model=-math.log(max(pm, 1e-3)), ll_market=-math.log(max(pk, 1e-3)) if pk else None))
    if not rows: return
    S = pd.DataFrame(rows)
    lines = ["# Netflix model - forward scorecard", "", f"_Updated {NOW:%Y-%m-%d %H:%M} UTC. Shadow pricing only._", "",
             f"Settled events scored: {len(S)}. Mean log loss (lower is better): model {S.ll_model.mean():.3f}"
             + (f", market at ~24h {S.ll_market.dropna().mean():.3f}" if S.ll_market.notna().any() else ""), "",
             "Backtest (test weeks, at open vs market at 24h): #1 model 1.40 vs market 1.46; #2 model 1.93 vs market 2.24.", "",
             "| event | winner | model P(winner) | market P(winner) ~24h |", "|---|---|---|---|"]
    for r in S.itertuples():
        lines.append(f"| {r.event} | {r.winner} | {r.model_p:.2f} | {'' if r.market_p_24h is None else f'{r.market_p_24h:.2f}'} |")
    (M / "scorecard.md").write_text("\n".join(lines) + "\n")


# ----------------------------------------------------------------- #2 fair value using the live #1 market (paper strategy B)
LIVE = re.compile(r"\bvs\.?\b|^raw\b|wwe|smackdown|fight|awards|live\b|\bbout\b", re.I)
HOL = re.compile(r"christmas|holiday|grinch|santa|xmas|noel|nutcracker|\belf\b|snow|reindeer|hanukkah", re.I)


def p2_with_p1(data, params, cat, week, titles, as_of, p1_last):
    """P(#2) per title from the chart+views+wiki model plus title flags and the #1 market's last prices
    (p1_last: {title: last traded Yes price in the #1 market}, normalised across the event)."""
    _, X2 = data.features(cat, week, titles, as_of)
    wk = pd.Timestamp(week)
    in_season = float(wk.month in (11, 12) or (wk.month == 1 and wk.day <= 10))
    live = np.array([1.0 if LIVE.search(t) else 0.0 for t in titles])
    hol = np.array([1.0 if HOL.search(t) else 0.0 for t in titles]) * in_season
    p = {t: min(max(v, 0.01), 0.99) for t, v in p1_last.items() if v is not None}
    tot = sum(p.values()) or 1.0
    lp1 = np.array([math.log(p[t] / tot) if t in p else math.log(0.01) for t in titles])
    has1 = np.array([1.0 if t in p else 0.0 for t in titles])
    X = np.column_stack([X2, live, hol, lp1, has1])
    _, p2 = p12(strengths(np.array(params["m2p1"]), X, cat))
    return {t: float(p2[i]) for i, t in enumerate(titles)}
