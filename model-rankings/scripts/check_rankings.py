#!/usr/bin/env python3
"""Check the model-rankings data and reports for internal consistency (UPDATING.md step 4).

Usage (from the repository root or anywhere):

    python3 model-rankings/scripts/check_rankings.py            # offline checks
    python3 model-rankings/scripts/check_rankings.py --sources  # also re-read the public sources

Offline checks
  AgenticModels-evidence.json
    - no duplicate (id, effort) configurations; missing-T rows are not also ranked
    - `fit` recomputes from `calibration_pairs` (a, b, R², residual SD, mx, xx, leave-one-out RMSE, df, t90)
    - one calibration pair per model; a pair whose values differ from the same configuration's
      current row is reported as a WARNING (the fit is frozen between deliberate refits)
    - every score is 0.4·T + 0.6·F; measured ranges weight F at 40% and 80%
    - every estimate is a + b·T with the clamped 90% prediction interval
    - `order` follows the unrounded score; `measured_rank` goes only to measured rows
  AgenticModels-ranking.md
    - ranked, provisional and calibration tables match the JSON row for row (values as printed,
      F links equal each row's `source`)
  OpenCode-Go-token-value.json / .md
    - every *_million = monthly allowance ÷ rate, for paid, fast-endpoint and upstream-removed rows
    - paid rows are sorted by unrounded output millions, and the main Markdown table keeps that order
    - every Markdown "Model / ..." table row matches its JSON row
  last-updated-date.txt reads "Updated on YYYY-MM-DD" (WARNING if it differs from the JSON as_of dates)

--sources (network)
  - fetches each ranked row's Artificial Analysis page and compares T (TB4.1), the legacy TB4.0 value
    and FC2 with the record for the same effort tag ("Reported reasoning" = untagged record)
  - fetches https://opencode.ai/inference/go/v1/models and compares allowances and base rates for
    token rows that carry an `id` (fast endpoints and upstream-removed rows are expected to be absent)

Exit status is 1 when any check fails; warnings do not fail the run.
"""
import argparse
import json
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOL = 1e-6
UA = "model-rankings-check/1.0"

failures, warnings = [], []


def fail(msg):
    failures.append(msg)


def warn(msg):
    warnings.append(msg)


def check(cond, msg):
    if not cond:
        fail(msg)
    return cond


def close(a, b, tol=TOL):
    return a is not None and b is not None and abs(a - b) <= tol


# ---------------------------------------------------------------- statistics
def t_quantile(p, df):
    """Student t quantile by bisection on a Simpson-integrated CDF (no SciPy needed)."""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def cdf(t):
        n = 4000
        h = t / n
        f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
        s = f(0) + f(t) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
        return 0.5 + s * h / 3

    lo, hi = 0.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) < p else (lo, mid)
    return (lo + hi) / 2


def ols(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    xx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / xx
    a = my - b * mx
    sse = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys))
    sst = sum((y - my) ** 2 for y in ys)
    return dict(n=n, a=a, b=b, mx=mx, xx=xx, r2=1 - sse / sst, residualSD=math.sqrt(sse / (n - 2)))


def loo_rmse(xs, ys):
    errs = []
    for i in range(len(xs)):
        f = ols(xs[:i] + xs[i + 1:], ys[:i] + ys[i + 1:])
        errs.append(ys[i] - (f["a"] + f["b"] * xs[i]))
    return math.sqrt(sum(e * e for e in errs) / len(errs))


# ---------------------------------------------------------------- markdown helpers
def md_tables(md):
    """Yield (header_cells, rows_of_cells, preceding_heading) for every pipe table."""
    lines = md.split("\n")
    heading = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            yield header, rows, heading
            i = j
            continue
        i += 1


def num(cell):
    """Parse '1,428.57', '**300**', '$60', '$0.002' -> float; '—' -> None."""
    s = cell.replace("*", "").replace(",", "").replace("$", "").strip()
    if s in ("—", "-", ""):
        return None
    return float(s)


def f1(x):
    return "—" if x is None else f"{x:.1f}"


def suffix(row_id):
    return row_id.replace("opencode-go/", "") + ("" if row_id.startswith("opencode-go/") else "†")


# ---------------------------------------------------------------- evidence checks
def check_evidence(d):
    R = d["ranked_configurations"]
    missing = d.get("unranked_configurations_missing_t", [])

    m = re.search(r"C\s*=\s*([0-9.]+)\*(\S+?)\+([0-9.]+)\*(\S+)", d.get("method", ""))
    check(m and float(m.group(1)) == 0.4 and float(m.group(3)) == 0.6,
          f"method {d.get('method')!r} is not C = 0.4*T + 0.6*F")

    seen = {}
    for r in R + missing:
        k = (r["id"], r["effort"])
        check(k not in seen, f"duplicate configuration {k}")
        seen[k] = r
    for r in missing:
        check(r.get("tb") is None, f"missing-T row has a T value: {r['id']} {r['effort']}")

    # fit
    f = d["fit"]
    pairs = d["calibration_pairs"]
    ids = [p["id"] for p in pairs]
    check(len(ids) == len(set(ids)), "calibration_pairs has more than one configuration for a model")
    xs, ys = [p["tb"] for p in pairs], [p["fc"] for p in pairs]
    g = ols(xs, ys)
    g["looRMSE"] = loo_rmse(xs, ys)
    for k in ["n", "a", "b", "r2", "residualSD", "mx", "xx", "looRMSE"]:
        check(close(f.get(k), g[k], 1e-6), f"fit.{k} = {f.get(k)} but calibration_pairs give {g[k]}")
    check(f.get("df") == g["n"] - 2, f"fit.df = {f.get('df')}, expected n - 2 = {g['n'] - 2}")
    t90 = t_quantile(0.95, g["n"] - 2)
    check(close(f.get("t90"), t90, 1e-3), f"fit.t90 = {f.get('t90')}, expected t(0.95, {g['n'] - 2}) = {t90:.4f}")
    rows_by_key = {(r["id"], r["effort"]): r for r in R}
    for p in pairs:
        r = rows_by_key.get((p["id"], p["effort"]))
        if r and (r["tb"] != p["tb"] or r["fc"] != p["fc"]):
            warn(f"calibration pair {p['id']} {p['effort']} (T={p['tb']}, F={p['fc']}) differs from the current row "
                 f"(T={r['tb']}, F={r['fc']}); expected while the fit is frozen, refit deliberately if needed")

    # rows
    a, b, sd, n, mx, xx = f["a"], f["b"], f["residualSD"], f["n"], f["mx"], f["xx"]
    for r in R:
        tag = f"{r['id']} {r['effort']}"
        T = r["tb"]
        if not check(T is not None, f"ranked row without T: {tag}"):
            continue
        if r["estimated"]:
            check(r["fc"] is None and r["measured_rank"] is None, f"estimated row has fc or measured_rank: {tag}")
            fe = a + b * T
            h = f["t90"] * sd * math.sqrt(1 + 1 / n + (T - mx) ** 2 / xx)
            lo, hi = max(0.0, fe - h), min(100.0, fe + h)
            check(close(r["fc_estimate"], fe), f"fc_estimate {r['fc_estimate']} != a + b*T = {fe}: {tag}")
            exp_score, exp_range = 0.4 * T + 0.6 * fe, [0.4 * T + 0.6 * lo, 0.4 * T + 0.6 * hi]
        else:
            check(r["fc"] is not None and r["fc_estimate"] is None, f"measured row lacks fc or has fc_estimate: {tag}")
            F = r["fc"]
            exp_score, exp_range = 0.4 * T + 0.6 * F, sorted([0.6 * T + 0.4 * F, 0.2 * T + 0.8 * F])
        check(close(r["score"], exp_score), f"score {r['score']} != {exp_score}: {tag}")
        check(len(r["range"]) == 2 and all(close(x, y) for x, y in zip(r["range"], exp_range)),
              f"range {r['range']} != {exp_range}: {tag}")
        if r.get("snapshot") != d.get("as_of"):
            warn(f"row snapshot {r.get('snapshot')} differs from as_of {d.get('as_of')}: {tag}")

    check([r["order"] for r in R] == list(range(1, len(R) + 1)), "order is not 1..N in list order")
    for x, y in zip(R, R[1:]):
        check(x["score"] > y["score"] or (close(x["score"], y["score"], 1e-12) and (x["id"], x["effort"]) <= (y["id"], y["effort"])),
              f"not sorted by unrounded score: {x['id']} {x['effort']} before {y['id']} {y['effort']}")
    measured = [r for r in R if not r["estimated"]]
    check([r["measured_rank"] for r in measured] == list(range(1, len(measured) + 1)),
          "measured_rank is not 1..M over measured rows in order")
    return measured, [r for r in R if r["estimated"]]


def check_ranking_md(md, d, measured, provisional):
    tables = list(md_tables(md))
    ranked = [t for t in tables if t[0] and t[0][0] == "Rank"]
    if check(len(ranked) == 1, f"expected one ranked table (header starting '| Rank |'), found {len(ranked)}"):
        header, rows, _ = ranked[0]
        legacy_col = next((i for i, h in enumerate(header) if "legacy" in h.lower()), None)
        check(len(rows) == len(measured), f"ranked table has {len(rows)} rows, JSON has {len(measured)} measured rows")
        for cells, r in zip(rows, measured):
            link = re.match(r"\[(.*?)\]\((.*?)\)", cells[4])
            got = cells[:4] + [link.group(1) if link else cells[4]] + cells[5:7]
            exp = [str(r["measured_rank"]), suffix(r["id"]), r["effort"], f1(r["tb"]), f1(r["fc"]), f1(r["score"]),
                   f"{r['range'][0]:.1f}–{r['range'][1]:.1f}"]
            check(got == exp, f"ranked table row {cells[:3]} != JSON {exp}")
            check(bool(link) and link.group(2) == r["source"], f"ranked table F link for {cells[1]} {cells[2]} != source")
            if legacy_col is not None:
                check(cells[legacy_col] == f1(r.get("tb40_legacy")), f"legacy column for {cells[1]} {cells[2]}")

    prov = [t for t in tables if any("Estimated F" in h for h in t[0])]
    if check(len(prov) == 1, f"expected one provisional table (an 'Estimated F' column), found {len(prov)}"):
        _, rows, _ = prov[0]
        exp = [[suffix(r["id"]), r["effort"], f1(r["tb"]), f1(r["fc_estimate"]), f1(r["score"]),
                f"{r['range'][0]:.1f}–{r['range'][1]:.1f}"] for r in provisional]
        check([c[:6] for c in rows] == exp, "provisional table does not match the estimated JSON rows")

    cal = [t for t in tables if t[0] and t[0][0].lower().startswith("calibration")]
    if cal:
        _, rows, _ = cal[0]
        exp = sorted((suffix(p["id"]) + " · " + p["effort"], f1(p["tb"]), f1(p["fc"])) for p in d["calibration_pairs"])
        check(sorted(tuple(c[:3]) for c in rows) == exp, "calibration table does not match calibration_pairs")
    else:
        warn("no calibration table found in AgenticModels-ranking.md")

    if f"{len(measured)} measured configurations" not in md:
        warn(f"ranking text never says '{len(measured)} measured configurations'; check the stated counts")


# ---------------------------------------------------------------- token-value checks
TOKEN_COLS = {
    "usage allowance": "monthly_allowance_usd", "console allowance": "monthly_allowance_usd",
    "go allowance": "monthly_allowance_usd", "monthly allowance": "monthly_allowance_usd",
    "input rate": "input_usd_per_million", "output rate": "output_usd_per_million",
    "cache read rate": "cache_read_usd_per_million",
    "input m/month": "input_million", "output m/month ↓": "output_million", "output m/month": "output_million",
    "cache read m/month": "cache_read_million",
}


def check_tokens(t, md):
    lists = {k: t.get(k, []) for k in ("paid_rows", "fast_endpoint_rows", "upstream_removed_models")}
    by_name = {}
    for lname, rows in lists.items():
        for r in rows:
            for kind in ("input", "output", "cache_read"):
                rate = r.get(f"{kind}_usd_per_million")
                if rate:
                    check(close(r.get(f"{kind}_million"), r["monthly_allowance_usd"] / rate),
                          f"{lname} {r['model']}: {kind}_million != allowance / rate")
            check(r["model"] not in by_name, f"token row name repeated: {r['model']}")
            by_name[r["model"]] = r
    out = [r["output_million"] for r in lists["paid_rows"]]
    check(out == sorted(out, reverse=True), "paid_rows are not sorted by unrounded output millions, highest first")

    main_found = False
    for header, rows, heading in md_tables(md):
        if not header or not header[0].lower().startswith("model /"):
            continue
        cols = [TOKEN_COLS.get(h.replace("*", "").strip().lower()) for h in header]
        if any("↓" in h for h in header):
            main_found = True
            check([c[0] for c in rows] == [r["model"] for r in lists["paid_rows"]],
                  "main token table order/names differ from paid_rows")
        for cells in rows:
            r = by_name.get(cells[0])
            if not check(r is not None, f"token table '{heading}' row {cells[0]!r} has no JSON row"):
                continue
            for cell, key in zip(cells, cols):
                if key:
                    v = num(cell)
                    want = r.get(key)
                    tol = 0.0051 if key.endswith("_million") else 1e-9
                    check(want is not None and v is not None and abs(v - want) <= tol,
                          f"token table '{heading}' {cells[0]} {key}: {cell} vs JSON {want}")
    check(main_found, "no main token table (a header with '↓') in OpenCode-Go-token-value.md")


# ---------------------------------------------------------------- source checks (network)
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.geturl(), resp.read().decode("utf-8", "replace")


def aa_records(page):
    s = page.replace('\\"', '"')
    ms = list(re.finditer(r'\{"id":"[0-9a-f-]{36}","slug":"([^"]+)","name":"([^"]+)"', s))
    recs = {}
    for i, m in enumerate(ms):
        seg = s[m.start():(ms[i + 1].start() if i + 1 < len(ms) else len(s))]
        get = lambda k: (re.search(r'"%s":(null|[-0-9.e]+)' % k, seg) or [None, None])[1]
        e = re.search(r'"effort":(null|\{"slug":"([^"]+)")', seg)
        pct = lambda x: None if x in (None, "null") else round(float(x) * 100, 1)
        recs.setdefault(m.group(1), dict(name=m.group(2), tb40=pct(get("terminalBench40")), tb41=pct(get("terminalBench41")),
                                         fc20=pct(get("frontiercode20")), effort=e.group(2) if e and e.group(2) else None))
    return recs


def effort_tag(label):
    m = re.search(r"\b(xhigh|max|high|medium|low)\b", label.lower())
    return m.group(1) if m else None


def check_sources(d, t):
    pages = {}
    R = d["ranked_configurations"] + d.get("unranked_configurations_missing_t", [])
    for r in R:
        tag = f"{r['id']} {r['effort']}"
        if r["source"] not in pages:
            try:
                final, body = fetch(r["source"])
                pages[r["source"]] = (final.rstrip("/").rsplit("/", 1)[1], aa_records(body))
            except Exception as e:  # network errors are failures: the value could not be confirmed
                pages[r["source"]] = (None, {})
                fail(f"could not fetch {r['source']}: {e}")
        release, recs = pages[r["source"]]
        if release is None:
            continue
        cands = [v for s, v in recs.items() if (s == release or s.startswith(release + "-")) and v["effort"] == effort_tag(r["effort"])]
        if len({v["name"] for v in cands}) > 1:
            cands = [v for v in cands if v["fc20"] == r["fc"]] or cands
        if not check(len({v["name"] for v in cands}) == 1,
                     f"{tag}: {len(cands)} Artificial Analysis records for effort {effort_tag(r['effort'])!r} on {release}"):
            continue
        v = cands[0]
        check(v["tb41"] == r["tb"], f"{tag}: T {r['tb']} but Artificial Analysis TB4.1 is {v['tb41']} ({v['name']})")
        check(v["fc20"] == r["fc"], f"{tag}: FC2 {r['fc']} but Artificial Analysis shows {v['fc20']} ({v['name']})")
        if "tb40_legacy" in r:
            check(v["tb40"] == r["tb40_legacy"], f"{tag}: tb40_legacy {r['tb40_legacy']} but Artificial Analysis TB4.0 is {v['tb40']}")

    try:
        _, body = fetch("https://opencode.ai/inference/go/v1/models")
        api = {m["id"]: m for m in json.loads(body)["data"]}
    except Exception as e:
        fail(f"could not fetch the Go model list: {e}")
        return
    for r in t.get("fast_endpoint_rows", []):
        m = api.get(r["id"])
        if not check(m is not None, f"fast endpoint {r['id']} missing from the live Go model list"):
            continue
        check((m.get("go") or {}).get("monthly_usage", {}).get("go") == r["monthly_allowance_usd"],
              f"{r['model']}: allowance differs from the live Go model list")
        if "peak" not in r["model"].lower():
            text = m["cost"]["text"]
            check(close(text["input"]["price"], r["input_usd_per_million"]) and close(text["output"]["price"], r["output_usd_per_million"]),
                  f"{r['model']}: base rates differ from the live Go model list")
    for r in t.get("upstream_removed_models", []):
        if r.get("id") in api:
            warn(f"{r['id']} is listed as upstream-removed but appears in the live Go model list again")


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dir", default=ROOT, help="model-rankings directory (default: this script's parent)")
    ap.add_argument("--sources", action="store_true", help="also re-read Artificial Analysis and the Go model list")
    args = ap.parse_args()
    p = lambda name: os.path.join(args.dir, name)

    d = json.load(open(p("AgenticModels-evidence.json"), encoding="utf-8"))
    t = json.load(open(p("OpenCode-Go-token-value.json"), encoding="utf-8"))
    ranking_md = open(p("AgenticModels-ranking.md"), encoding="utf-8").read()
    token_md = open(p("OpenCode-Go-token-value.md"), encoding="utf-8").read()
    stamp = open(p("last-updated-date.txt"), encoding="utf-8").read().strip()

    measured, provisional = check_evidence(d)
    check_ranking_md(ranking_md, d, measured, provisional)
    check_tokens(t, token_md)
    m = re.fullmatch(r"Updated on (\d{4}-\d{2}-\d{2})", stamp)
    if check(m, f"last-updated-date.txt is {stamp!r}, expected 'Updated on YYYY-MM-DD'"):
        for name, data in (("evidence", d), ("token-value", t)):
            if data.get("as_of") != m.group(1):
                warn(f"{name} JSON as_of {data.get('as_of')} differs from last-updated-date.txt {m.group(1)}")
    if args.sources:
        check_sources(d, t)

    print(f"{len(measured)} measured + {len(provisional)} provisional configurations, "
          f"{d['fit']['n']} calibration pairs, {len(t.get('paid_rows', []))} paid token rows"
          + (" (sources re-read)" if args.sources else ""))
    for w in warnings:
        print("WARNING:", w)
    for f_ in failures:
        print("FAIL:", f_)
    print(f"{'FAILED' if failures else 'OK'}: {len(failures)} failure(s), {len(warnings)} warning(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
