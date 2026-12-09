"""
Download Netflix's official weekly Top 10 data files (the settlement source
for Kalshi's Netflix ranking markets) into data/.

Tries the known direct file URLs first; if Netflix blocks plain requests,
falls back to a headless browser that opens the Top 10 page and follows the
download links it finds there.
"""
import json
import pathlib
import sys
from datetime import datetime, timezone

import requests

FILES = ["all-weeks-countries.tsv", "all-weeks-global.tsv", "most-popular.tsv"]
BASES = [
    "https://www.netflix.com/tudum/top10/data/",
    "https://top10.netflix.com/data/",
]
PAGE = "https://www.netflix.com/tudum/top10"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
OUT = pathlib.Path("data")
OUT.mkdir(exist_ok=True)


def looks_valid(name, body):
    head = body[:300].decode("utf-8", "ignore")
    return "\t" in head and ("week" in head) and len(body) > 10_000


def try_direct():
    got = {}
    for name in FILES:
        for base in BASES:
            try:
                r = requests.get(base + name, headers={"User-Agent": UA}, timeout=60)
                if r.ok and looks_valid(name, r.content):
                    got[name] = (base + name, r.content)
                    break
                print(f"  {base+name}: {r.status_code} {len(r.content)}B")
            except Exception as e:
                print(f"  {base+name}: {e}")
    return got


def try_browser(missing):
    from playwright.sync_api import sync_playwright
    got = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(user_agent=UA)
        page.goto(PAGE, wait_until="networkidle", timeout=90_000)
        links = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
        links = [l for l in links if l.endswith(".tsv") or ".tsv?" in l]
        print("  links on page:", links)
        for name in missing:
            cands = [l for l in links if name in l] + [base + name for base in BASES]
            for url in cands:
                r = page.request.get(url, timeout=90_000)
                body = r.body()
                if r.ok and looks_valid(name, body):
                    got[name] = (url, body)
                    break
                print(f"  browser {url}: {r.status} {len(body)}B")
        b.close()
    return got


def main():
    got = try_direct()
    missing = [n for n in FILES if n not in got]
    if missing:
        print("direct download missed", missing, "- trying browser")
        try:
            got.update(try_browser(missing))
        except Exception as e:
            print("browser fallback failed:", e)
    status = {"fetched_at": datetime.now(timezone.utc).isoformat(), "files": {}}
    for name, (url, body) in got.items():
        (OUT / name).write_bytes(body)
        status["files"][name] = {"url": url, "bytes": len(body),
                                 "rows": body.count(b"\n")}
    status["missing"] = [n for n in FILES if n not in got]
    (OUT / "status.json").write_text(json.dumps(status, indent=2))
    print(json.dumps(status, indent=2))
    if "all-weeks-countries.tsv" not in got:
        sys.exit(1)


if __name__ == "__main__":
    main()
