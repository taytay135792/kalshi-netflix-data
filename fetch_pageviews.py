"""
Daily Wikipedia page views for every title Kalshi has listed in its Netflix #1 / #2 markets.
Free, official Wikimedia API; read-only. Launched in the background by paper_netflix.py once a day.

  data/wiki/article_map.csv   Kalshi title -> Wikipedia article (+ runner-up candidates, so bad matches can be fixed)
  data/wiki/overrides.csv     optional manual fixes: title,article  (create/edit by hand; wins over the search)
  data/wiki/pageviews.csv     article, date, views  (all-access, users only, en.wikipedia), from 2024-12-01
  data/wiki/log.txt
"""
import csv, json, pathlib, re, time, urllib.parse
from datetime import datetime, timedelta, timezone
import requests

KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
WIKI = "https://en.wikipedia.org/w/api.php"
PV = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{a}/daily/{s}/{e}"
UA = {"User-Agent": "kalshi-netflix-research/1.0 (https://github.com/taytay135792/kalshi-netflix-data; read-only research)"}
SERIES = ["KXNETFLIXRANKSHOW", "KXNETFLIXRANKSHOWRUNNERUP", "KXNETFLIXRANKMOVIE", "KXNETFLIXRANKMOVIERUNNERUP"]
START = "20241201"
W = pathlib.Path("data/wiki"); W.mkdir(parents=True, exist_ok=True)
NOW = datetime.now(timezone.utc)
LOG = []
S = requests.Session(); S.headers.update(UA)


def log(m): LOG.append(f"{datetime.now(timezone.utc):%H:%M:%S} {m}")


def get(url, params=None):
    for a in range(6):
        try:
            r = S.get(url, params=params, timeout=30)
            if r.status_code == 429: time.sleep(2 + 3 * a); continue
            if r.status_code == 404: return None
            r.raise_for_status(); return r.json()
        except requests.RequestException:
            time.sleep(1 + a)
    return None


def kalshi_titles():
    out, years = {}, {}
    for s in SERIES:
        kind = "TV" if "SHOW" in s else "Films"
        for ep, extra in (("/markets", {}), ("/historical/markets", {})):
            cur = None
            while True:
                p = {"series_ticker": s, "limit": 1000, **extra}
                if cur: p["cursor"] = cur
                d = get(KALSHI + ep, p) or {}
                for m in d.get("markets", []):
                    t = (m.get("yes_sub_title") or "").strip()
                    if t:
                        out.setdefault(t, kind)
                        y = int(str(m.get("open_time") or m.get("created_time") or "2026")[:4])
                        years[t] = min(years.get(t, y), y)
                cur = d.get("cursor")
                if not cur or not d.get("markets"): break
    return out, years


def base_name(t):
    return re.sub(r"[:\s]*(Season|Part|Volume|Limited Series|Book|Chapter|Collection)\b.*$", "", t, flags=re.I).strip(" :-") or t


def exists(titles):
    """Which of these article titles exist (following redirects) and are not disambiguation pages."""
    ok = {}
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        d = get(WIKI, {"action": "query", "titles": "|".join(chunk), "redirects": 1, "prop": "pageprops",
                       "ppprop": "disambiguation", "format": "json"}) or {}
        q = d.get("query", {})
        red = {r["from"]: r["to"] for r in q.get("redirects", []) + q.get("normalized", [])}
        good = {p["title"] for p in q.get("pages", {}).values()
                if "missing" not in p and "invalid" not in p and "disambiguation" not in p.get("pageprops", {})}
        for t in chunk:
            tt = red.get(red.get(t, t), red.get(t, t))
            if tt in good: ok[t] = tt
    return ok


def guesses(title, kind, year):
    base = base_name(title)
    ys = [year, year - 1, year + 1, year - 2] if year else []
    if kind == "TV":
        g = [f"{base} (TV series)"] + [f"{base} ({y} TV series)" for y in ys] + [f"{base} (miniseries)", f"{base} (American TV series)",
             f"{base} (docuseries)", f"{base} (South Korean TV series)", base]
    else:
        g = [f"{base} (film)"] + [f"{base} ({y} film)" for y in ys] + [f"{base} (American film)", base]
    return g


def resolve(title, kind, year=None):
    g = guesses(title, kind, year)
    ok = exists(g)
    for t in g:
        if t in ok: return ok[t], g[:3], "exact"
    base = base_name(title)
    hint = "television series" if kind == "TV" else "film"
    d = get(WIKI, {"action": "query", "list": "search", "srsearch": f"{base} {hint} Netflix", "srlimit": 5, "format": "json"}) or {}
    cands = [h["title"] for h in d.get("query", {}).get("search", [])]
    nb = re.sub(r"[^a-z0-9]", "", base.lower())
    strict = [c for c in cands if re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)", "", c).lower()) == nb]
    return (strict[0] if strict else ""), cands[:3], "search"


def main():
    titles, years = kalshi_titles(); log(f"kalshi titles: {len(titles)}")
    mp = {r["title"]: r for r in csv.DictReader(open(W / "article_map.csv"))} if (W / "article_map.csv").exists() else {}
    ov = {r["title"]: r["article"] for r in csv.DictReader(open(W / "overrides.csv"))} if (W / "overrides.csv").exists() else {}
    for t, kind in titles.items():
        if t in mp and mp[t].get("method") in ("exact", "search2") and t not in ov: continue
        if t in ov:
            mp[t] = dict(title=t, kind=kind, article=ov[t], source="override", method="override", candidates="")
            continue
        art, cands, how = resolve(t, kind, years.get(t)); time.sleep(0.05)
        mp[t] = dict(title=t, kind=kind, article=art, source="auto", method=how if how == "exact" else "search2", candidates=" | ".join(cands))
    with open(W / "article_map.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["title", "kind", "article", "source", "method", "candidates"], extrasaction="ignore"); w.writeheader(); w.writerows(sorted(mp.values(), key=lambda r: r["title"]))
    log(f"mapped {sum(1 for r in mp.values() if r['article'])} of {len(mp)} titles")
    # page views: refetch the last 10 days for everyone (Wikimedia fills in late), full history for new articles
    have = {}
    pvf = W / "pageviews.csv"
    rows = list(csv.DictReader(open(pvf))) if pvf.exists() else []
    for r in rows: have.setdefault(r["article"], set()).add(r["date"])
    end = (NOW - timedelta(days=1)).strftime("%Y%m%d"); recent = (NOW - timedelta(days=10)).strftime("%Y%m%d")
    keep = {(r["article"], r["date"]): r for r in rows}
    n = 0
    for art in sorted({r["article"] for r in mp.values() if r["article"]}):
        s = recent if art in have else START
        d = get(PV.format(a=urllib.parse.quote(art.replace(" ", "_"), safe=""), s=s, e=end))
        for it in (d or {}).get("items", []):
            dt = it["timestamp"][:8]; keep[(art, dt)] = dict(article=art, date=dt, views=it["views"])
        n += 1; time.sleep(0.05)
    with open(pvf, "w", newline="") as f:
        w = csv.DictWriter(f, ["article", "date", "views"]); w.writeheader(); w.writerows(sorted(keep.values(), key=lambda r: (r["article"], r["date"])))
    log(f"pageviews: {n} articles, {len(keep)} rows")
    (W / "log.txt").write_text("\n".join(LOG) + "\n")
    (W / "downloaded_v2.txt").write_text(NOW.strftime("%Y-%m-%d"))


def maybe_launch():
    """Called from paper_netflix.py: start main() in the background at most once a day."""
    import subprocess, sys
    stamp, lock = W / "downloaded_v2.txt", pathlib.Path("/tmp/nf_wiki.lock")
    if stamp.exists() and stamp.read_text().strip() == NOW.strftime("%Y-%m-%d"): return
    if lock.exists() and time.time() - lock.stat().st_mtime < 3 * 3600: return
    lock.write_text(NOW.isoformat())
    subprocess.Popen([sys.executable, "-c", "import fetch_pageviews,pathlib\ntry: fetch_pageviews.main()\nfinally: pathlib.Path('/tmp/nf_wiki.lock').unlink(missing_ok=True)"],
                     stdout=open(W / "stdout.txt", "w"), stderr=subprocess.STDOUT, start_new_session=True)


if __name__ == "__main__":
    main()
