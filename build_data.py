"""Aggregate the per-athlete CSV into one record per race -> data.js"""
import pandas as pd, json, sys
src = sys.argv[1] if len(sys.argv) > 1 else "../IM_data_from_2010.csv"
d = pd.read_csv(src, low_memory=False)
d["exception"] = d.exception.fillna("None")
# plausible bounds (seconds) to drop timing glitches (zeros, 70.3 data mixed in, etc.)
B = {"s": (1800, 10800), "b": (13500, 40000), "r": (8800, 40000), "o": (25200, 86400)}
col = {"s": "st", "b": "bt", "r": "rt", "o": "ot"}
MIN_AVG_N = 20  # fewest athletes a race average may be based on
d = d[d.fs != "DQ"]
# an athlete's segment times only count if swim+T1+bike+T2+run adds up to the finish time (within 1%)
tot = d.st + d.t1t.fillna(0) + d.bt + d.t2t.fillna(0) + d.rt
d["ok"] = ((tot - d.ot).abs() / d.ot < 0.01) & (d.fs == "FIN")
out = []
for rid, g in d.groupby("race_id"):
    fin = g[g.fs == "FIN"]
    med = fin.ot.median()
    rec = dict(id=int(rid), name=g.race_name.iloc[0], comp=g.competition.iloc[0],
               year=int(g.year.iloc[0]), date=g.race_date.dropna().iloc[0] if g.race_date.notna().any() else None,
               exc=g.exception.iloc[0], reg=len(g), start=int((g.fs != "DNS").sum()), fin=len(fin),
               bad=int(not (med >= 30000)))  # median finish < 8h20 => not a genuine full-distance result set
    rec["avg"] = {}
    for key, sub in (("A", g), ("M", g[g.g == "Male"]), ("F", g[g.g == "Female"])):
        vals, avgs = [], []
        for m in "sbro":
            lo, hi = B[m]
            s = fin if m == "o" else sub[sub.ok]
            s = s[(s[col[m]] >= lo) & (s[col[m]] <= hi)]
            if m == "o": s = s[s.index.isin(sub.index)]
            if len(s):
                r = s.loc[s[col[m]].idxmin()]
                vals.append([int(r[col[m]]), str(r.n)])
                # mean time of the same athletes, plus how many were counted (for weighted yearly means)
                # only trust it if enough athletes are counted: >= 20 and >= half of this group's finishers
                nfin = int((sub.fs == "FIN").sum())
                ok_n = len(s) >= max(MIN_AVG_N, 0.5 * nfin)
                avgs.append([int(round(s[col[m]].mean())), int(len(s))] if ok_n else None)
            else:
                vals.append(None); avgs.append(None)
        rec[key] = vals          # best: [seconds, athlete] per swim/bike/run/overall
        rec["avg"][key] = avgs   # mean: [seconds, athletes counted] per swim/bike/run/overall
    out.append(rec)
out.sort(key=lambda r: (r["date"] or str(r["year"]), r["name"]))
open("data.js", "w").write("window.RACES=" + json.dumps(out, separators=(",", ":"), ensure_ascii=False) + ";")
print(len(out), "races;", sum(r["bad"] for r in out), "flagged")
