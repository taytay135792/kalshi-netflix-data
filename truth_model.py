"""Frozen fair-value model for the weekly Truth Social post-count markets (fitted Dec 13, 2026).

Each ET day has a busyness multiplier G ~ Gamma(k, k); baseline mu = EWMA of past daily counts
(half-life H days); posts arrive through the day following a time-of-day profile (10-minute bins,
trailing 90 days). Posts seen so far today barely change the forecast for the rest of today
(weight w), because posts come in bursts. Future whole days are independent NegBin(k2, mean mu).
The final count's distribution is computed exactly (no simulation).
Parameters are frozen for the paper test: do not re-tune during it.
"""
import csv
import pathlib

import numpy as np
import pandas as pd
from scipy import stats

ET = "America/New_York"
BINS = 144
MAXN = 1500
PARAMS = dict(H=14.0, k=1.0, k2=2.0, w=0.02, prof_days=90)


def load_times(paths, cutoff=None):
    """Post times (ET) from any of our post files, de-duplicated by id, removed posts dropped."""
    seen = {}
    for p in paths:
        p = pathlib.Path(p)
        if not p.exists():
            continue
        with p.open() as f:
            for r in csv.DictReader(f):
                if str(r.get("removed", "0")) in ("1", "True", "true"):
                    seen[r["id"]] = None
                    continue
                if r["id"] in seen:
                    continue
                ca = r.get("created_at") or r.get("pub_date")
                if ca:
                    seen[r["id"]] = ca
    t = pd.to_datetime(pd.Series([v for v in seen.values() if v]), utc=True, format="ISO8601")
    if cutoff is not None:
        t = t[t <= cutoff]
    return t.dt.tz_convert(ET).sort_values().reset_index(drop=True)


class Model:
    def __init__(self, times, H, k, k2, w, prof_days):
        self.t = times
        self.ts = times.map(lambda x: x.timestamp()).to_numpy()
        self.k, self.k2, self.w, self.prof_days = k, k2, w, prof_days
        day = times.dt.tz_localize(None).dt.normalize()
        self.first = day.min()
        idx = pd.date_range(self.first, day.max() + pd.Timedelta(days=30), freq="D")
        self.daily = day.value_counts().reindex(idx, fill_value=0).to_numpy().astype(float)
        a = 0.5 ** (1 / H)
        ew = np.zeros(len(idx))
        m = self.daily[:30].mean()
        for i in range(len(idx)):
            ew[i] = m
            m = a * m + (1 - a) * self.daily[i]
        self.ew = np.maximum(ew, 0.5)
        self.tod = (times.dt.hour * 60 + times.dt.minute).to_numpy() // 10
        self.dayidx = (day - self.first).dt.days.to_numpy()
        self._prof = {}

    def profile(self, di):
        key = di // 7
        if key not in self._prof:
            m = (self.dayidx < key * 7) & (self.dayidx >= key * 7 - self.prof_days)
            h = np.bincount(self.tod[m], minlength=BINS).astype(float) + 0.5
            self._prof[key] = np.concatenate([[0], np.cumsum(h / h.sum())])
        return self._prof[key]

    def frac(self, ts_et):
        di = (ts_et.tz_localize(None).normalize() - self.first).days
        cp = self.profile(di)
        b = (ts_et.hour * 60 + ts_et.minute + ts_et.second / 60) / 10
        lo = int(b)
        return di, cp[lo] + (cp[min(lo + 1, BINS)] - cp[lo]) * (b - lo)

    def count_between(self, a, b):
        return int(np.searchsorted(self.ts, b, "left") - np.searchsorted(self.ts, a, "left"))

    def dist(self, start, end, now):
        """pmf of the final count in [start, end) seen at `now` (ET timestamps), plus count so far."""
        known = max(now, start)
        n_sofar = self.count_between(start.timestamp(), known.timestamp())
        di, F = self.frac(known)
        mu = self.ew[min(di, len(self.ew) - 1)]
        day_start = known.normalize()
        n_today = self.count_between(max(day_start, start).timestamp(), known.timestamp())
        x = np.arange(MAXN)
        pm = np.zeros(MAXN)
        pm[0] = 1.0
        if known < end:
            a = self.k + self.w * n_today
            b = self.k + self.w * mu * F
            pm = stats.nbinom.pmf(x, a, b / (b + mu * (1 - F)))
            nfut = int(round((end - (day_start + pd.Timedelta(days=1))).total_seconds() / 86400))
            if nfut > 0:
                one = stats.nbinom.pmf(x, self.k2, self.k2 / (self.k2 + mu))
                pm = np.fft.irfft(np.fft.rfft(pm, 2 * MAXN) * np.fft.rfft(one, 2 * MAXN) ** nfut)[:MAXN]
                pm = np.clip(pm, 0, None)
        pm = pm / pm.sum()
        out = np.zeros(MAXN)
        out[n_sofar:] = pm[:MAXN - n_sofar]
        return out, n_sofar, mu


def bracket_prob(pmf, m):
    st, fl, cap = m.get("strike_type"), m.get("floor_strike"), m.get("cap_strike")
    c = np.concatenate([[0], np.cumsum(pmf)])            # c[j] = P(X < j)
    j = lambda v: int(min(max(v, 0), len(pmf)))
    if st == "less":
        return c[j(cap)]
    if st == "less_or_equal":
        return c[j(cap + 1)]
    if st == "greater":
        return 1 - c[j(fl + 1)]
    if st == "greater_or_equal":
        return 1 - c[j(fl)]
    if st == "between":
        return c[j(cap + 1)] - c[j(fl)]
    return float("nan")
